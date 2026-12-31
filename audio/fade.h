/* The choice and the fade of the two games, on their own so that test_sound.py can run two of them side by side.
   level 0..1 is also the gain (a straight line). No two songs at once: a side that is silent starts only when the other has
   made no sound for QUIET_MS (clear). A side still sounding that is wanted again turns round where it is. A game that is gone
   stops saying it sounds, so nothing waits for it longer than QUIET_MS. */
#define OUT_MS 2000
#define CUT_MS 200      /* leaving at a gap: its song has ended, only the next one's first notes would be faded */
#define IN_MS 1500
#define QUIET_MS 400
#define TURN_MS 300000  /* after this long a change is wanted, and made at the next gap in the heard side's own sound */
static float fade_step(float level, int want, int clear, float ms, float out_ms) {
    if (!want) { level -= ms / out_ms; return level > 0 ? level : 0; }
    if (level <= 0 && !clear) return 0;
    level += ms / IN_MS;
    return level < 1 ? level : 1;
}
/* Whose turn it is ('a' or 'b', in memory both games share), as one side sees it. told: 'a' or 'b', the server's demand (a big
   battle, the other game not playing, sound.off), or '-', free. fresh: the server wrote lately; if not, the side stays.
   gap: this side's own song has just ended. Only the side whose turn it is passes it on, so only one side ever writes then. */
static char turn_step(char turn, long long *since, long long now, char told, char me, int fresh, int alone, int gap) {
    char next = turn;
    if (alone) next = me;
    else if (told == 'a' || told == 'b') next = told;
    else if (told == '-' && fresh && gap && turn == me && now - *since >= TURN_MS) next = me == 'a' ? 'b' : 'a';
    if (next != turn) *since = now;
    return next;
}
