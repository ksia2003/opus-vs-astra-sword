/* SDL3.dll in front of the real one (SDL3_real.dll, the port's own file under another name). Everything is passed on
   except the ways to open a playback device: whatever the port asks for, only the virtual cable is opened, found by its
   exact full name, and only when exactly one device has it. No cable: no device, and the port runs on in silence.
   Two games share the cable: with SWORD_HEARD and SWORD_LANE set, one of the two is heard at a time, on each process's own
   device gain (fade.h). SWORD_HEARD names a file the server writes: 'a' or 'b' demands that side, '-' leaves it to the games:
   after five minutes the turn passes at the next gap between two songs of the heard one (gap.h), which each game finds in the
   sound it queues itself. SWORD_ON names a small file the sounding side keeps saying its letter in, for the speaker mark.
   Nothing here can stop a game: whatever fails, the gain stays where it is.
   The port's program itself stays the same file, so its addresses and its hash do not change. Built by build.py. */
#include <windows.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <math.h>
#include "fade.h"
#include "gap.h"

typedef uint32_t ID;
__declspec(dllimport) ID *SDL_GetAudioPlaybackDevices(int *count);
__declspec(dllimport) const char *SDL_GetAudioDeviceName(ID id);
__declspec(dllimport) ID SDL_GetAudioStreamDevice(void *stream);
__declspec(dllimport) bool SDL_SetAudioDeviceGain(ID id, float gain);   /* both safe from any thread (SDL_audio.h) */
__declspec(dllimport) float SDL_GetAudioDeviceGain(ID id);              /* -1 once the device is closed */
__declspec(dllimport) void SDL_free(void *p);
__declspec(dllimport) bool SDL_SetError(const char *fmt, ...);

#ifndef CABLE
#define CABLE "CABLE Input(VB-Audio Virtual Cable)"
#endif
#define ALONE 1000  /* ms the other side has to be without sound before this one takes over by itself */
#define FIRST 60000 /* the same before the other has ever been there: the two start a little apart, and a begins */
#define TICK 20
typedef void *(*OpenStream)(ID, const void *, void *, void *);
typedef ID (*OpenDevice)(ID, const void *);
static void *real(const char *name) { return (void *)GetProcAddress(GetModuleHandleA("SDL3_real.dll"), name); }

/* --- which side is heard ------------------------------------------------------------------------------------------ */
static SRWLOCK lock = SRWLOCK_INIT;
static ID open_ids[16];
static int count;
static HANDLE mine;                     /* exists while this game has sound open: the other side looks for it */
static char side, told = '-';           /* side 0: not one of two games, nothing is changed */
static int fresh;                       /* the server's file was written within the last ten seconds */
static const char *path, *on_path;
static float level;                     /* 0 silent .. 1 heard */
/* shared by the two games: when each last made sound (tick ms), whose turn it is (0: a) and since when */
typedef struct { volatile LONG64 sounded[2]; volatile LONG64 turn, since; } Shared;
static Shared own, *shared = &own;
static volatile LONG gapped;            /* set on the game's audio thread, taken by the fading thread */
static struct { void *stream; int channels, is_float, rate; Gap gap; } heard_in[4];
typedef bool (*PutData)(void *, const void *, int);
static PutData put_data;
static bool started;

static void read_told(void) {
    HANDLE f = CreateFileA(path, GENERIC_READ, FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE, NULL, OPEN_EXISTING, 0, NULL);
    if (f == INVALID_HANDLE_VALUE) return;
    char c = 0;
    DWORD n = 0;
    FILETIME wrote, is;
    if (ReadFile(f, &c, 1, &n, NULL) && n == 1 && (c == 'a' || c == 'b' || c == '-')) told = c;
    GetSystemTimeAsFileTime(&is);
    fresh = GetFileTime(f, NULL, NULL, &wrote) &&
        (((LONG64)is.dwHighDateTime << 32 | is.dwLowDateTime) - ((LONG64)wrote.dwHighDateTime << 32 | wrote.dwLowDateTime)) < 100000000LL;
    CloseHandle(f);
}

static int clear(ULONGLONG now) { return (LONG64)now - InterlockedCompareExchange64(&shared->sounded[side == 'a'], 0, 0) >= QUIET_MS; }
static char turn_now(void) { return InterlockedCompareExchange64(&shared->turn, 0, 0) == 'b' ? 'b' : 'a'; }

/* "a 1798450000": the side that sounds and when. The overlay ignores an old line (a game without this file, or both gone). */
static void say_on(void) {
    char line[32];
    int n = snprintf(line, sizeof line, "%c %lld", side, (long long)time(NULL));
    HANDLE f = CreateFileA(on_path, GENERIC_WRITE, FILE_SHARE_READ | FILE_SHARE_WRITE | FILE_SHARE_DELETE, NULL, CREATE_ALWAYS, 0, NULL);
    DWORD w = 0;
    if (f == INVALID_HANDLE_VALUE) return;
    WriteFile(f, line, (DWORD)n, &w, NULL);
    CloseHandle(f);
}

static DWORD WINAPI mix(void *unused) {
    ULONGLONG last = GetTickCount64(), looked = 0, gone = 0, said = 0;
    float applied = -1;
    bool other = true, met = false;     /* met: the other game has had sound while we looked */
    float out_ms = OUT_MS;
    (void)unused;
    for (;;) {
        Sleep(TICK);
        ULONGLONG now = GetTickCount64();
        bool look = now - looked >= 100;
        if (look) {
            looked = now;
            read_told();
            HANDLE h = OpenMutexA(SYNCHRONIZE, FALSE, side == 'a' ? "Local\\SwordSound-b" : "Local\\SwordSound-a");
            other = h != NULL;
            if (h) CloseHandle(h);
            if (other) { gone = 0; met = true; } else if (!gone) gone = now;
        }
        char was = turn_now();
        long long since = InterlockedCompareExchange64(&shared->since, 0, 0);
        int gap = InterlockedExchange(&gapped, 0);
        if (gap) { fprintf(stderr, "[cable] side %c gap at tick %llu\n", side, (unsigned long long)now); fflush(stderr); }
        char turn = turn_step(was, &since, (long long)now, told, side, fresh, !other && gone && now - gone >= (met ? ALONE : FIRST), gap);
        if (turn != was) {
            InterlockedExchange64(&shared->since, since);
            InterlockedExchange64(&shared->turn, turn);
        }
        /* the turn passed on at our own gap: we leave fast */
        if (turn != was && was == side && told == '-') { out_ms = CUT_MS; fprintf(stderr, "[cable] turn passed at a gap\n"); fflush(stderr); }
        int want = turn == side;
        if (want) out_ms = OUT_MS;                  /* a later demand takes the full fade again */
        float ms = (float)(now - last);
        last = now;
        AcquireSRWLockExclusive(&lock);
        float before = level;
        level = fade_step(level, want, clear(now), ms, out_ms);
        float g = level;
        if (count && g > 0) InterlockedExchange64(&shared->sounded[side == 'b'], (LONG64)now);
        if (look || g != applied) {
            for (int i = 0; i < count;) {
                bool ok = g != applied ? SDL_SetAudioDeviceGain(open_ids[i], g) : SDL_GetAudioDeviceGain(open_ids[i]) >= 0;
                if (ok) i++; else open_ids[i] = open_ids[--count];
            }
            applied = g;
            if (!count && mine) { CloseHandle(mine); mine = NULL; }
        }
        ReleaseSRWLockExclusive(&lock);
        if (on_path && level > 0 && count && (before == 0 || now - said >= 500)) { said = now; say_on(); }
        if (before != level && (level == 0 || level == 1)) {
            fprintf(stderr, "[cable] side %c %s at tick %llu\n", side, level == 1 ? "heard" : "quiet", (unsigned long long)now);
            fflush(stderr);
        }
    }
}

/* A device just opened, still paused: it gets the present gain before it makes a sound. */
static void join(ID device) {
    if (!device) return;
    AcquireSRWLockExclusive(&lock);
    if (!started) {
        const char *lane = getenv("SWORD_LANE");
        path = getenv("SWORD_HEARD");
        started = true;
        if (path && lane && (lane[0] == 'a' || lane[0] == 'b') && !lane[1]) {
            side = lane[0];
            on_path = getenv("SWORD_ON");
            HANDLE m = CreateFileMappingA(INVALID_HANDLE_VALUE, NULL, PAGE_READWRITE, 0, sizeof own, "Local\\SwordSound-turn");
            void *view = m ? MapViewOfFile(m, FILE_MAP_ALL_ACCESS, 0, 0, sizeof own) : NULL;
            if (view) shared = view;        /* never unmapped: it lasts as long as the game */
            InterlockedCompareExchange64(&shared->since, (LONG64)GetTickCount64(), 0);
            read_told();
            if (told == 'a' || told == 'b') InterlockedExchange64(&shared->turn, told);
            level = turn_now() == side && clear(GetTickCount64());
            HANDLE t = CreateThread(NULL, 0, mix, NULL, 0, NULL);
            if (t) CloseHandle(t);
            else { level = side == 'a'; }
        }
    }
    if (side) {
        if (count == 16) memmove(open_ids, open_ids + 1, --count * sizeof *open_ids);
        open_ids[count++] = device;
        SDL_SetAudioDeviceGain(device, level);
        if (!mine) mine = CreateMutexA(NULL, FALSE, side == 'a' ? "Local\\SwordSound-a" : "Local\\SwordSound-b");
    }
    ReleaseSRWLockExclusive(&lock);
}

/* --- listening for the gap between two songs ------------------------------------------------------------------------ */
/* Called under the game's first call for this stream, before anything is put into it. */
static void listen_to(void *stream, const void *spec) {
    const int *s = spec;                    /* SDL_AudioSpec: format, channels, freq */
    if (!s || (s[0] != 0x8010 && s[0] != 0x8120)) return;   /* S16LE, F32LE: the two the port opens */
    put_data = (PutData)real("SDL_PutAudioStreamData");
    static int next;
    int at = -1;
    for (int i = 0; i < 4; i++) if (heard_in[i].stream == stream) at = i;
    if (at < 0) at = next++ % 4;
    heard_in[at].stream = NULL;
    memset(&heard_in[at].gap, 0, sizeof heard_in[at].gap);
    heard_in[at].channels = s[1];
    heard_in[at].rate = s[2];
    heard_in[at].is_float = s[0] == 0x8120;
    heard_in[at].stream = stream;
}

/* On the game's audio thread: a sum of squares and nothing that can wait. */
__declspec(dllexport) bool SDL_PutAudioStreamData(void *stream, const void *data, int bytes) {
    PutData put = put_data ? put_data : (PutData)real("SDL_PutAudioStreamData");
    bool ok = put && put(stream, data, bytes);
    for (int i = 0; ok && side && data && i < 4; i++)
        if (heard_in[i].stream == stream) {
            if (gap_feed(&heard_in[i].gap, data, bytes, heard_in[i].channels, heard_in[i].is_float, heard_in[i].rate))
                InterlockedExchange(&gapped, 1);
            break;
        }
    return ok;
}

/* --- only the cable ----------------------------------------------------------------------------------------------- */
static ID cable(void) {
    int n = 0, hits = 0;
    ID found = 0, *all = SDL_GetAudioPlaybackDevices(&n);
    for (int i = 0; all && i < n; i++) {
        const char *name = SDL_GetAudioDeviceName(all[i]);
        if (name && !strcmp(name, CABLE)) { found = all[i]; hits++; }
    }
    if (all) SDL_free(all);
    if (hits != 1 || !found || found >= 0xFFFFFFFEu) {
        fprintf(stderr, "[cable] silent: %d devices of that name among %d\n", hits, n);
        fflush(stderr);
        SDL_SetError("the virtual cable is not there exactly once");
        return 0;
    }
    return found;
}

__declspec(dllexport) void *SDL_OpenAudioDeviceStream(ID asked, const void *spec, void *callback, void *user) {
    ID id = cable();
    OpenStream open = (OpenStream)real("SDL_OpenAudioDeviceStream");
    void *stream = id && open ? open(id, spec, callback, user) : NULL;
    fprintf(stderr, "[cable] stream asked %08x, opened %u %s\n", asked, stream ? id : 0, stream ? SDL_GetAudioDeviceName(id) : "nothing");
    fflush(stderr);
    if (stream) { join(SDL_GetAudioStreamDevice(stream)); listen_to(stream, spec); }
    return stream;
}

__declspec(dllexport) ID SDL_OpenAudioDevice(ID asked, const void *spec) {
    ID id = cable();
    OpenDevice open = (OpenDevice)real("SDL_OpenAudioDevice");
    ID device = id && open ? open(id, spec) : 0;
    fprintf(stderr, "[cable] device asked %08x, opened %u\n", asked, device ? id : 0);
    fflush(stderr);
    join(device);
    return device;
}
