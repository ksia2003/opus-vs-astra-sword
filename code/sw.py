"""sw.py : eyes and hands for the Sword port, from outside the program. Reads the panes of the last whole frame (every word and button on the screen, where it stands, whether it is shown) and the
game's own cursor; presses buttons by writing the state the port keeps for its tests. Nothing is stopped and nothing is searched: all places are known by name (symbols.py) or by the game's classes."""
import ctypes, math, re, struct, subprocess, sys, time
from ctypes import wintypes as w
K = ctypes.WinDLL("kernel32", use_last_error=True); P = ctypes.WinDLL("psapi"); U64 = ctypes.c_uint64
K.OpenProcess.restype = w.HANDLE; K.ReadProcessMemory.argtypes = [w.HANDLE, U64, ctypes.c_void_p, ctypes.c_size_t, ctypes.POINTER(ctypes.c_size_t)]; K.WriteProcessMemory.argtypes = K.ReadProcessMemory.argtypes
P.EnumProcessModules.argtypes = [w.HANDLE, ctypes.c_void_p, w.DWORD, ctypes.POINTER(w.DWORD)]
AT = dict(buttons=0x195dda8, stick=0x195ddb0, rec=0x1a4d4b0, nrec=0x1a4d49c, cur=0x1a4d498, snap=0x1a6d4b0, snap_i=0x1a6e6e0, present=0x1a4d490)      # symbols.py, port 0.3.3
KIND = {0x700260d7b0: "pane", 0x700260d8c8: "parts", 0x700260d9d8: "picture", 0x700260dd50: "text", 0x700260e118: "window"}
BTN = {n: 1 << i for i, n in enumerate("A B X Y LSTICK RSTICK L R ZL ZR PLUS MINUS LEFT UP RIGHT DOWN".split())}
guest = lambda p: 0x7000000000 <= p < 0x7800000000


def identify(h):
    # Use the same kernel handle for identity, reads and writes. It cannot be
    # redirected to the next process when Windows recycles the process ID.
    handle=w.HANDLE(h)
    born,end,kernel,user=U64(),U64(),U64(),U64()
    path=ctypes.create_unicode_buffer(32768)
    size=w.DWORD(len(path))
    if not K.GetProcessTimes(handle,*map(ctypes.byref,(born,end,kernel,user))) or not K.QueryFullProcessImageNameW(handle,0,path,ctypes.byref(size)):
        raise RuntimeError('Sword identity unavailable')
    return K.GetProcessId(handle),born.value,path.value

class Sword:
    found=None  # solo: (pid, start) of the game last found, so that a turn does not start tasklist
    def __init__(self):
        import lane
        from pathlib import Path
        self.h=lane.open_bound(Path(__file__).resolve().parent,sys.argv,
                               lambda pid:K.OpenProcess(0x438,False,pid),identify)
        if self.h is None and Sword.found:
            h = K.OpenProcess(0x438, False, Sword.found[0]); code = w.DWORD()
            # The same start time and still running (259): the very process. Anything else is looked up anew.
            if h and K.GetExitCodeProcess(w.HANDLE(h), ctypes.byref(code)) and code.value == 259 and identify(h)[:2] == Sword.found: self.h = h
            elif h: K.CloseHandle(w.HANDLE(h))
        if self.h is None:
            m = re.search(r'"SwShRecomp.exe","(\d+)"', subprocess.run(["tasklist", "/FI", "IMAGENAME eq SwShRecomp.exe", "/FO", "CSV", "/NH"], capture_output=True, text=True, errors="replace").stdout)
            if not m: raise RuntimeError("Sword is not running")
            self.h = K.OpenProcess(0x438, False, int(m[1]))
            if self.h:
                try: Sword.found = identify(self.h)[:2]
                except RuntimeError: Sword.found = None
        a = (ctypes.c_void_p * 4)(); n = w.DWORD(); P.EnumProcessModules(self.h, a, ctypes.sizeof(a), ctypes.byref(n)); self.base = a[0]

    def rd(self, a, n):
        b = ctypes.create_string_buffer(n); g = ctypes.c_size_t(); K.ReadProcessMemory(self.h, a, b, n, ctypes.byref(g)); return b.raw[:g.value]

    def close(self): K.CloseHandle(w.HANDLE(self.h))
    def wr(self, a, d): g = ctypes.c_size_t(); return bool(K.WriteProcessMemory(self.h, a, d, len(d), ctypes.byref(g)))
    def at(self, k, f): return struct.unpack(f, self.rd(self.base + AT[k], struct.calcsize(f)))
    def frame(self): return self.at("present", "<Q")[0]

    def _list(self):
        """Which panes the last whole frame had. The port fills two lists in turn: the full one is taken in one go, and only counts when no swap came in between."""
        for _ in range(200):
            c = self.at("cur", "<i")[0]; d = self.rd(self.base + AT["nrec"], 8); n = min(struct.unpack_from("<i", d, 4 * (c ^ 1))[0], 8192)
            L = self.rd(self.base + AT["rec"] + (c ^ 1) * 8192 * 8, 8 * n) if n > 0 else b""
            if L and self.at("cur", "<i")[0] == c: return struct.unpack(f"<{len(L) // 8}Q", L)
        return ()

    def panes(self):
        """The shown panes of the last whole frame, in drawing order."""
        L = self._list(); D, out = {}, []
        def body(p):
            if p not in D: d = self.rd(p, 0xE0) if guest(p) else b""; D[p] = d if len(d) == 0xE0 else None
            return D[p]
        def shown(p):
            for _ in range(32):
                d = body(p)
                if d is None: return True
                if not d[0x58] & 1 or not d[0x59]: return False
                p = struct.unpack_from("<Q", d, 0x18)[0]
            return True
        for p in dict.fromkeys(L):
            d = body(p)
            if d is None or not shown(p): continue
            m = struct.unpack_from("<12f", d, 0x70); W, H = (s * math.hypot(*v) for s, v in zip(struct.unpack_from("<2f", d, 0x50), ((m[0], m[4]), (m[1], m[5])))); bp = d[0x5B]; cx, cy = 960 + m[3], 540 - m[7]
            cx += (0, W / 2, -W / 2)[bp % 3]; cy += (0, H / 2, -H / 2)[min(bp // 3, 2)]; x = dict(p=p, kind=KIND.get(struct.unpack_from("<Q", d)[0], "?"), name=d[0xB0:0xC8].split(b"\0")[0].decode("latin1"), x=round(cx), y=round(cy), w=round(W), h=round(H), alpha=d[0x5A])
            if x["kind"] == "text": x["text"] = self.words(struct.unpack_from("<Q", d, 0xD8)[0])
            u = struct.unpack_from("<Q", d, 0x18)[0]; x["up"] = u; x["of"] = body(u)[0xB0:0xC8].split(b"\0")[0].decode("latin1") if guest(u) and body(u) else ""; out.append(x)
        return out

    def words(self, p, n=400):
        if not guest(p): return ""
        d = self.rd(p, 2 * n) or self.rd(p, 64); d = d[:len(d) // 2 * 2]; k = next((i for i in range(0, len(d), 2) if d[i:i+2] == b"\0\0"), len(d)); return d[:k].decode("utf-16le", "replace")

    def screen(self): return [x for x in self.panes() if x["kind"] == "text" and x.get("text", "").strip() and x["alpha"]]

    def chosen(self, L=None):
        """The button the game has marked, by name and place: menus without a hand show a pane `selectunselect` in it, the others have the game's own cursor picture beside it."""
        L = L or self.panes(); by = {x["p"]: x for x in L}
        def part(x):
            while x and x["kind"] != "parts": x = by.get(x["up"])
            return x
        for x in L:
            if x["name"] == "selectunselect" and (q := part(x)): return q
        c = next((x for x in L if x["name"].startswith("P_cursor") and x["w"] > 4), None); B = [x for x in L if x["kind"] == "parts" and x["name"].startswith("L_") and 16 <= x["w"] < 1900]
        if c and B: return min(B, key=lambda b: math.hypot(max(abs(b["x"] - c["x"]) - b["w"] / 2, 0), max(abs(b["y"] - c["y"]) - b["h"] / 2, 0)))
        # The new game's photo line-up and Yes/No pair have no hand, and their marker goes by another name.
        marked = [q for x in L if x["name"] == "N_selectunselect_00" and x["alpha"] and (q := part(x)) and q["name"].startswith(("L_player_", "L_yesno_"))]
        return marked[0] if len(marked) == 1 else None

    def frames(self, n, tmax=3):
        f, t = self.frame(), time.monotonic()
        while self.frame() - f < n and time.monotonic() - t < tmax: time.sleep(.0005)

    def press(self, *names, hold=3, after=5):
        """hold, after: in frames, so that one press is one step at any speed."""
        self.wr(self.base + AT["buttons"], struct.pack("<Q", sum(BTN[n] for n in names))); self.frames(hold); self.wr(self.base + AT["buttons"], bytes(8)); self.frames(after)

    def stick(self,x,y,seconds):
        # Legacy probes pass 30 Hz game seconds.
        self.wr(self.base+AT["stick"],struct.pack("<2i",int(x*32767),int(y*32767)))
        try:self.frames(max(1,round(seconds*30)),tmax=8)
        finally:self.wr(self.base+AT["stick"],bytes(8))

    def locate(self, lo=0x7C000000, hi=0x90000000, step=1 << 28):
        """Where the hero's place (x, height, z) is kept this time: it moves with every start. Looks for numbers that follow a step and the step back, along x or along z, whichever is free;
        then walks in all four directions and keeps those that followed both ways. Right is +x, up is -z. Returns the addresses."""
        import numpy as np; H = 0x7240000000; cand = {}
        snap = lambda a: np.frombuffer(b"".join((self.rd(H + b, 1 << 24) or b"").ljust(1 << 24, b"\0") for b in range(a, min(a + step, hi), 1 << 24)), "<f4")
        walk = lambda x, y: (self.stick(x, y, .15), self.frames(12))
        for a in range(lo, hi, step):
            for (x, y), j in (((1, 0), 0), ((0, -1), 2)):
                A = snap(a); walk(x, y); B = snap(a); walk(-x, -y); C = snap(a)
                with np.errstate(all="ignore"):
                    d, e = B - A, C - B; ok = np.isfinite(d) & np.isfinite(e) & (np.abs(d) > 30) & (np.abs(d) < 3000) & (d * e < 0) & (np.abs(d + e) < np.abs(d) * .7) & (np.sign(d) == 1); k = np.nonzero(ok)[0] - j; k = k[(k >= 0) & (k < len(A) - 2)]
                    k = k[(np.abs(A[k + 1]) < 5000) & (np.abs(A[k + 1] - B[k + 1]) < 40) & (np.abs(A[k]) < 2e5) & (np.abs(A[k + 2]) < 2e5) & (np.abs(A[k + 2 - j] - B[k + 2 - j]) < 200)]
                for i in k: cand.setdefault(H + a + 4 * int(i), 0)
        at = lambda a: struct.unpack("<3f", self.rd(a, 12) or bytes(12)); path = {a: [at(a)] for a in cand}
        for x, y in ((0, -1), (-1, 0), (0, 1), (1, 0), (0, -1)):
            walk(x, y)
            for a in path: path[a].append(at(a))
        good = []
        for a, p in path.items():
            X = [q[0] for q in p]; Z = [q[2] for q in p]
            if all(math.isfinite(v) for v in X + Z) and max(X) - min(X) > 60 and max(Z) - min(Z) > 60: good.append((a, tuple(round(v) for v in p[-1])))
        g = {}
        for a, v in good: g.setdefault((v[0], v[2]), []).append(a)
        return max(g.values(), key=len) if g else []


if __name__ == "__main__":
    s = Sword(); t = time.time(); L = s.panes(); print("frame", s.frame(), len(L), "panes shown, read in", round(1000 * (time.time() - t), 1), "ms")
    for x in L:
        if x["kind"] == "text" and x["text"].strip(): print(x["of"] + "/" + x["name"], (x["x"], x["y"]), repr(x["text"])[:90])
    print("chosen", (s.chosen(L) or {}).get("name"))
    for b in sys.argv[1:]: s.press(b); s.frames(12); print(b, "->", (s.chosen() or {}).get("name"))
