"""보스 음악 시안을 작곡해 굽는다. python3 tools/bossbgm.py [a b c]  → art/drafts/music/boss/<키>.mp3
fluidsynth와 FluidR3_GM.sf2(MIT)가 있어야 한다: apt-get install fluidsynth fluid-soundfont-gm
세 바퀴를 이어 연주하고 가운데 한 바퀴만 잘라, 잔향까지 이음매 없이 돈다"""
import os, random, struct, subprocess, sys, tempfile
import numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = ROOT + '/art/drafts/music/boss/'
SF = '/usr/share/sounds/sf2/FluidR3_GM.sf2'; TQ = 480
PC = dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)
def midi(n): return 12 * (int(n[-1]) + 1) + PC[n[0]] + n.count('#') - n[1:].count('b')
def line(s, t=0):                       # 'E5:1 r:.5 E3+B3:2' → (박, 길이, 음들). 길이를 빼면 앞 길이
    o = []; d = 1
    for tok in s.replace('|', ' ').split():
        n, _, l = tok.partition(':'); d = float(l) if l else d
        if n != 'r': o.append((t, d, [midi(x) for x in n.split('+')]))
        t += d
    return o, t
class Song:
    def __init__(s, bpm, bars): s.bpm, s.beats, s.ev, s.setup, s.r, s.dub = bpm, bars * 4, [], [], random.Random(7), {}
    def inst(s, ch, prog, vol, pan=64, rev=50): s.setup += [(0xC0 | ch, prog), (0xB0 | ch, 7, vol), (0xB0 | ch, 10, pan), (0xB0 | ch, 91, rev)]
    def note(s, ch, t, d, n, v): t += s.r.uniform(-.008, .008) if t > 0 else 0; s.ev += [(t, 1, 0x90 | ch, n, max(1, min(127, int(v + s.r.uniform(-5, 5))))), (min(t + d, s.beats - .01), 0, 0x80 | ch, n, 0)]
    def mel(s, ch, bar, text, v=100, up=0, leg=.95, bars=None):
        o, t = line(text, bar * 4); assert bars is None or abs(t - bar * 4 - bars * 4) < 1e-6, (bar, t / 4 - bar, text[:40])
        for a, d, ns in o:
            for n in ns:
                for c in (ch, *s.dub.get(ch, ())): s.note(c, a, d * leg, n + up, v + (7 if a % 2 == 0 else 0))
    def beat(s, bar, n, pat, key, v=100, ch=9, div=4):   # 'x..x' 한 마디. X는 세게, o는 약하게
        for b in range(bar, bar + n):
            for i, c in enumerate(pat):
                if c != '.': s.note(ch, b * 4 + i / div, .2, key, v + {'X': 18, 'x': 0, 'o': -32}[c])
    def smf(s, loops):
        tk = lambda b: round(b * TQ); L = tk(s.beats); ev = sorted((tk(max(0, t)) + L * k, *m) for k in range(loops) for t, *m in s.ev); out = bytearray(b'\0\xff\x51\3' + round(6e7 / s.bpm).to_bytes(3, 'big'))
        for m in s.setup: out += b'\0' + bytes(m)
        last = 0
        for t, _, *m in ev:
            d = t - last; last = t; q = [d & 127]
            while d := d >> 7: q.append(d & 127 | 128)
            out += bytes(q[::-1]) + bytes(m)
        out += b'\x8f\0\xff\x2f\0'; return b'MThd' + struct.pack('>IHHH', 6, 0, 1, TQ) + b'MTrk' + struct.pack('>I', len(out)) + out
TRI = {'': (0, 4, 7), 'm': (0, 3, 7), '5': (0, 7, 12)}
def ch(name, lo):                       # 화음을 lo 이상에서 쌓는다
    q = 'm' if name.endswith('m') else ''; r = midi(name.rstrip('m') + '4') % 12; return sorted(lo + (r + i - lo) % 12 for i in TRI[q])
def root(name, lo): r = midi(name.rstrip('m') + '4') % 12; return lo + (r - lo) % 12

def folk():                             # A 민요 전쟁 릴: 피들이 빠르게 달리고 백파이프와 뿔피리가 받는다
    s = Song(156, 40); F, W, P, S, B, H, T, G = range(8)
    s.inst(F, 40, 112, 52, 45); s.inst(8, 48, 100, 70, 60); s.inst(W, 73, 90, 82, 60); s.inst(P, 109, 62, 74, 50); s.inst(S, 48, 78, 64, 60); s.inst(B, 43, 112, 60, 30); s.inst(H, 60, 104, 44, 70); s.inst(T, 116, 118, 64, 60); s.inst(G, 25, 74, 96, 30); s.setup += [(0xB9, 7, 104), (0xB9, 91, 45)]
    s.dub = {F: (8,)}
    A = 'E5:.5 B4 E5 F#5 G5 F#5 E5 B4 | E5 F#5 G5 A5 B5 A5 G5 F#5 | D5 A4 D5 E5 F#5 E5 D5 A4 | D5 E5 F#5 A5 G5 F#5 E5 D5 | C5 G4 C5 E5 G5 E5 C5 G4 | D5 F#5 A5 F#5 D5 E5 F#5 D5 | E5 G5 B5 G5 A5 F#5 D5 F#5 | '
    A1, A2 = A + 'B4 D#5 F#5 A5 G5 F#5 D#5 B4', A + 'E5:.5 D5:.25 E5:.25 B4:.5 D5 E5:1 E5:1'
    M = 'B5:1.5 A5:.5 G5:1 D5 | A5:1.5 B5:.5 A5:1 F#5 | G5:1.5 F#5:.5 E5:1 B4 | C5:1 E5 G5:2 | '
    M1, M2 = M + 'B5:1.5 C6:.5 D6:1 B5 | A5:1.5 G5:.5 F#5:1 A5 | G5:1 E5 C5 E5 | F#5:2 D#5', M + 'E5:1 G5 C6 B5 | A5:1.5 B5:.5 A5:1 F#5 | G5:1 F#5 E5 D#5 | E5:1 B4:.5 D5:.5 E5:2'
    ca, cb = 'Em Em D D C D Em B'.split(), 'G D Em C G D C B'.split(); cb2 = 'G D Em C C D B Em'.split(); cc = 'Em Em C C Am Am B B'.split()
    CH = ca + ca[:7] + ['Em'] + cb + cc + cb2
    s.mel(F, 0, A1, 104, bars=8); s.mel(F, 8, A2, 108, bars=8); s.mel(W, 8, A2, 88, 12, bars=8)
    s.mel(P, 16, M1, 100, bars=8); s.mel(H, 16, M1, 104, -12, bars=8); s.mel(F, 16, M1, 88, bars=8)
    R = 'E5:.5 r r E5 r E5 G5 F#5 | E5:.5 r r B4 r D5 E5:1 |'; s.mel(H, 24, R + R.replace('E5', 'C5').replace('G5', 'E5').replace('F#5', 'D5').replace('B4', 'G4') + 'A4:.5 r r A4 r A4 C5 B4 | A4:.5 r r E4 r G4 A4:1 | B4:.5 r B4 r B4 r C5 r | B4:.25 B4 B4 B4 D#5:.5 D#5 F#5 F#5 A5:1', 108, 0, bars=8)
    s.mel(F, 26, 'G5:.25 E5 G5 E5 C5 E5 G5 E5 C6 G5 E5 G5 C6 G5 E5 C5 | E5:.5 G5 C6 B5 A5 G5 E5 G5', 100, bars=2); s.mel(F, 28, 'A5:.25 E5 A5 E5 C5 E5 A5 E5 C6 A5 E5 A5 C6 A5 E5 C5 | A5:.5 B5 C6 B5 A5 G5 E5 C5 | B4:.25 D#5 F#5 B5 F#5 D#5 B4 D#5 F#5 B5 D#6 B5 F#5 D#5 B4 D#5 | F#5 G5 F#5 E5 D#5 E5 F#5 G5 A5 G5 A5 B5 C6 B5 A5 F#5', 104, bars=4)
    s.mel(F, 32, M2, 108, 0, bars=8); s.mel(W, 32, M2, 92, 12, bars=8); s.mel(P, 32, M2, 100, bars=8); s.mel(H, 32, M2, 100, -12, bars=8)
    for b, c in enumerate(CH):
        big = 16 <= b < 24 or b >= 32; r = root(c, 28); th = ch(c, 52)
        for i, a in enumerate((1, 0, 0, 1, 0, 0, 1, 0)): s.note(B, b * 4 + i / 2, .42, r + (12 if i in (3, 6) else 0), 98 + 18 * a)
        for n in th: s.note(S, b * 4, 3.95, n + (12 if big else 0), 88 if big else 70)
        if b >= 8:
            for i in (0, .75, 1.5, 2, 2.75, 3.5):
                for n in th: s.note(G, b * 4 + i, .4, n, 88)
    s.beat(0, 40, 'X..x..x.X..x..x.', 41, 92, T); s.beat(8, 32, '..o.x.o...o.x.oo', 53, 88, T)
    s.beat(0, 40, 'X...x...X...x...', 35, 96); s.beat(8, 16, '....X.......X..o', 38, 78); s.beat(32, 8, '....X..o....X.oo', 38, 88); s.beat(8, 32, 'x.o.x.o.x.o.x.o.', 54, 62)
    for b in (0, 8, 16, 24, 32, 36): s.note(9, b * 4, 1, 49, 102)
    for b in (7, 15, 23, 31, 39): s.mel(T, b, 'r:2 E3:.25 E3 E3 E3 B2 B2 E2 E2', 112, bars=1); s.beat(b, 1, '........xxxxXXXX', 38, 74)
    return s
def chip():                             # B 도트 록: 사각파 선율, 디스토션 기타, 드럼
    s = Song(168, 44); L, L2, GL, GR, B, A, S, K = 0, 1, 2, 3, 4, 5, 6, 7
    s.inst(L, 80, 84, 64, 45); s.inst(L2, 81, 52, 74, 60); s.inst(GL, 30, 72, 22, 25); s.inst(GR, 29, 74, 106, 25); s.inst(B, 34, 112, 64, 10); s.inst(A, 80, 40, 92, 55); s.inst(S, 48, 70, 64, 60); s.inst(K, 61, 88, 50, 50); s.setup += [(0xC9, 16), (0xB9, 7, 118), (0xB9, 91, 28)]
    V = 'A5:1 E5:.5 A5 C6:1 B5:.5 A5 | A5:1.5 G5:.5 F5:1 C5 | G5:1 D5:.5 G5 B5:1 A5:.5 G5 | '
    V1, V2 = V + 'G5:1 E5 B4 E5', V + 'E6:1 B5:.5 E6 G#5:1 B5'
    W = 'A5:1 E5:.5 A5 C6:1 D6:.5 E6 | F6:1.5 E6:.5 D6:1 C6 | D6:1 B5:.5 G5 B5:1 D6 | C6:.5 B5 A5 G#5 A5:2'
    C1 = 'C6:1.5 A5 F5:1 | D6:1.5 B5 G5:1 | E6:2 C6:1 A5 | A5:.5 B5 C6 D6 E6:2 | F6:1.5 E6 C6:1 | D6:1.5 B5 D6:1 | E6:2 G#5:1 B5 | E6:1 D6 B5 G#5'
    C2 = C1.rsplit('|', 2)[0] + '| E6:1.5 D6 B5:1 | C6:.5 B5 G#5 B5 A5:2'
    CH = 'Am F G Em Am F G E Am F G E Am F G Am'.split() + 'F G Am Am F G E E'.split() + 'Dm Dm Am Am Dm Dm E E'.split() + 'F G Am Am F G E Am'.split() + 'Am F G E'.split(); assert len(CH) == 44
    s.mel(L, 0, V1, 108, bars=4); s.mel(L, 4, V2, 108, bars=4); s.mel(L, 8, V2, 110, bars=4); s.mel(L, 12, W, 112, bars=4); s.mel(L2, 8, V2, 90, -12, bars=4); s.mel(L2, 12, W, 90, -12, bars=4)
    s.mel(L, 16, C1, 114, bars=8); s.mel(L2, 16, C1, 96, -12, bars=8); s.mel(K, 16, C1, 92, -12, bars=8)
    Q = 'D5:.25 F5 A5 D6 A5 F5 D5 F5 A5 D6 F6 D6 A5 F5 D5 A4 |'; s.mel(L, 24, Q + 'D6:.75 C6:.75 A5:.5 F5:1 E5 |' + 'C5:.25 E5 A5 C6 A5 E5 C5 E5 A5 C6 E6 C6 A5 E5 C5 A4 |' + 'E6:.75 D6:.75 C6:.5 A5:1 G5 |' + Q + 'F6:.75 E6:.75 D6:.5 A5:1 D6 |' + 'E5:.25 G#5 B5 E6 B5 G#5 E5 G#5 B5 E6 G#6 E6 B5 G#5 E5 B4 | E6:.5 E6:.25 E6 E6:.5 F6 E6 D6 B5 G#5', 110, bars=8)
    s.mel(L, 32, C2, 118, bars=8); s.mel(L2, 32, C2, 98, -12, bars=8); s.mel(K, 32, C2, 98, -12, bars=8)
    s.mel(L, 40, 'A5:.5 r A5 r:1 A5:.5 C6 E6 | F6:.5 r F6 r:1 E6:.5 C6 A5 | G5:.5 r G5 r:1 B5:.5 D6 G6 | G#6:.25 E6 B5 G#5 E6 B5 G#5 E5 B5:.5 D6 E6:1', 112, bars=4)
    for b, c in enumerate(CH):
        r = root(c, 40); big = 16 <= b < 24 or 32 <= b < 40; th = ch(c, 64)
        for i in range(8):
            hit = i in (0, 3, 6)
            for g in (GL, GR):
                if big and i: continue
                for n in (r, r + 7, *((r + 12,) if hit or big else ())): s.note(g, b * 4 + i / 2, 3.8 if big else (.45 if hit else .2), n, 112 if hit else 86)
            s.note(B, b * 4 + i / 2, .42, r - 12 + (12 if i in (5,) else 0), 112 if hit else 96)
        for i in range(16): s.note(A, b * 4 + i / 4, .2, (th + [th[0] + 12])[(0, 1, 2, 3, 2, 1)[i % 6]] + 12, 84)
        if big or 24 <= b < 32:
            for n in th: s.note(S, b * 4, 3.95, n, 92)
    s.beat(0, 16, 'X.....x.X.x.....', 36, 106); s.beat(16, 8, 'X..x..x.X..x..x.', 36, 106); s.beat(24, 8, 'X.......X.......', 36, 104); s.beat(32, 8, 'X..x..x.X..x..x.', 36, 108); s.beat(40, 4, 'X.....x...X.X.X.', 36, 108)
    s.beat(0, 24, '....X.......X...', 38, 106); s.beat(24, 7, 'o.ooX.o.o.ooX.oo', 38, 96); s.beat(31, 1, 'xxxxxxxxXXXXXXXX', 38, 96); s.beat(32, 12, '....X.......X...', 38, 108)
    s.beat(0, 16, 'X.o.x.o.x.o.x.o.', 42, 84); s.beat(16, 8, 'X.x.x.x.x.x.x.x.', 51, 84); s.beat(24, 8, 'X...x...x...x...', 42, 88); s.beat(32, 12, 'X.x.x.x.x.x.x.x.', 51, 88)
    for b in (0, 8, 16, 20, 24, 32, 36, 40): s.note(9, b * 4, 1, 49, 112)
    for b in (7, 15, 23, 43): s.mel(9, b, 'r:2 D3:.25 D3 C3 C3 A2 A2 F2 F2', 110, bars=1)
    return s
def orch():                             # C 거대한 괴수전: 낮은 현이 몰아치고 호른과 트롬본이 노래한다
    s = Song(144, 36); C, V, H, TB, TR, TI, TK, BL, W, VS = 0, 1, 2, 3, 4, 5, 6, 7, 8, 10
    s.inst(C, 48, 116, 74, 45); s.inst(V, 48, 92, 40, 70); s.inst(H, 60, 118, 46, 80); s.inst(11, 61, 100, 78, 75); s.inst(TB, 57, 98, 84, 65); s.inst(TR, 56, 84, 72, 70); s.inst(TI, 47, 118, 60, 70); s.inst(TK, 116, 122, 66, 70); s.inst(BL, 14, 84, 56, 90); s.inst(W, 44, 82, 70, 70); s.inst(VS, 43, 112, 70, 40); s.setup += [(0xC9, 48), (0xB9, 7, 100), (0xB9, 91, 80)]
    s.dub = {H: (11,)}
    M = 'D4:3 A4:1 | Bb4:2 A4:1 F4 | G4:3 D5:1 | C#5:2 A4 | '
    M1, M2 = M + 'D5:3 E5:1 | F5:2 E5:1 D5 | Bb4:2 G4:1 Bb4 | A4:4', M + 'F5:3 E5:1 | D5:2 Bb4:1 D5 | E5:2 C#5:1 E5 | D5:4'
    K = 'A5:2 F5:1 D5 | F5:2 D5:1 Bb4 | C5:1.5 F5:.5 A5:2 | G5:1.5 F5:.5 E5:1 C5 | Bb5:2 A5:1 G5 | A5:2 F5:1 D5 | Eb5:1.5 G5:.5 Bb5:2 | A5:2 C#6'
    CH = 'Dm Bb Gm A Dm Bb Gm A'.split() + 'Dm Bb Gm A Dm Bb A Dm'.split() + 'Dm Bb F C Gm Dm Eb A'.split() + 'Dm Dm Eb Eb'.split() + 'Dm Bb F C Gm Dm A A'.split(); assert len(CH) == 36
    s.mel(H, 0, M1, 110, bars=8); s.mel(H, 8, M2, 114, bars=8); s.mel(TB, 8, M2, 100, -12, bars=8); s.mel(TR, 12, M2.split('|', 4)[4], 96, bars=4)
    s.mel(H, 16, K, 114, -12, bars=8); s.mel(TR, 16, K, 104, bars=8); s.mel(V, 16, K, 108, 12, bars=8)
    s.mel(TB, 24, 'D3:.5 r D3 r:1 D3:.5 F3 G#3 | A3:1 G#3 F3 D3 | Eb3:.5 r Eb3 r:1 Eb3:.5 G3 A3 | Bb3:1 A3 G3 E3', 116, bars=4); s.mel(H, 24, 'D4:.5 r D4 r:1 D4:.5 F4 G#4 | A4:1 G#4 F4 D4 | Eb4:.5 r Eb4 r:1 Eb4:.5 G4 A4 | Bb4:1 A4 G4 E4', 112, bars=4)
    K2 = K.rsplit('|', 2)[0] + '| C#6:2 A5:1 E5 | A5:1 G5 E5 C#5'
    s.mel(H, 28, K2, 118, -12, bars=8); s.mel(TR, 28, K2, 110, bars=8); s.mel(V, 28, K2, 114, 12, bars=8); s.mel(TB, 28, K2, 104, -24, bars=8)
    for b, c in enumerate(CH):
        r = root(c, 38); th = ch(c, 50); big = b >= 16 and not 24 <= b < 28; x = [0, 0, th[1] - th[0] if th[0] % 12 == r % 12 else 7, 0, 0, 7, 0, 12]
        for i in range(8): s.note(C, b * 4 + i / 2, .3, r + x[i], 118 if i in (0, 3, 6) else 90); s.note(VS, b * 4 + i / 2, .34, r - 12, 116 if i in (0, 3, 6) else 88)
        if b >= 4:
            up = ch(c, 69)
            for i in range(16): s.note(W, b * 4 + i / 4, .24, (up + [up[0] + 12])[(0, 1, 2, 3, 2, 1, 0, 1)[i % 8]], 104 if i % 4 == 0 else 78) if not big else None
        for n in th:
            if big: s.note(W, b * 4, 3.95, n + 12, 100); s.note(TB, b * 4, 1.9, n, 84) if b < 24 else None
        rt = root(c, 38)
        for t, v in ((0, 118), (1.5, 92), (3, 104)) if b % 2 == 0 else ((0, 112), (1.5, 92), (2.5, 92), (3, 104), (3.5, 108)): s.note(TI, b * 4 + t, .5, rt, v)
        if b % 4 == 0: s.note(BL, b * 4, 3.5, root(c, 60), 104)
    s.beat(0, 36, 'X..x..x.X.x...x.', 40, 100, TK); s.beat(8, 28, '....x..o....x.oo', 47, 92, TK); s.beat(16, 8, '....x.oo....x.oo', 38, 78); s.beat(28, 8, '....X.oo....X.oo', 38, 86); s.beat(0, 36, 'X.......X.......', 36, 100)
    for b in (0, 8, 16, 20, 24, 28, 32): s.note(9, b * 4, 2, 49, 106)
    for b in (7, 15, 23, 27, 35): s.beat(b, 1, '........xxxxXXXX', 38, 82); s.mel(TK, b, 'r:2 C3:.25 C3 C3 C3 G2 G2 E2 E2', 118, bars=1)
    return s
# 채널마다 목표 크기(dB)와 음색. 악기를 따로 구워 크기를 맞춘 뒤 섞는다
LEAD = 'highpass=f=160,equalizer=f=3000:t=q:w=1:g=-5,lowpass=f=8500'; MID = 'highpass=f=150,equalizer=f=400:t=q:w=1:g=-3'; BASS = 'lowpass=f=2600,equalizer=f=75:t=q:w=1:g=4'
DRUM = 'equalizer=f=62:t=q:w=1:g=5,equalizer=f=350:t=q:w=1:g=-3,equalizer=f=4500:t=q:w=1:g=3,acompressor=threshold=-22dB:ratio=3:attack=20:release=120'; TAIKO = 'equalizer=f=70:t=q:w=1:g=4,equalizer=f=2500:t=q:w=1:g=3'
MIX = {'a': {0: (0, LEAD), 8: (-5, LEAD), 1: (-7, LEAD), 2: (-6, LEAD), 5: (-2, LEAD), 3: (-11, MID), 7: (-11, MID), 4: (-3, BASS), 6: (-2, TAIKO), 9: (-3, DRUM)},
 'b': {0: (0, LEAD), 1: (-5, LEAD), 7: (-7, LEAD), 2: (-9, MID), 3: (-9, MID), 5: (-16, MID), 6: (-12, MID), 4: (-4, BASS), 9: (-1, DRUM)},
 'c': {2: (0, 'highpass=f=90'), 11: (-3, LEAD), 3: (-5, 'highpass=f=80'), 4: (-6, LEAD), 1: (-5, LEAD), 8: (-14, MID), 0: (-5, 'highpass=f=60'), 10: (-5, BASS), 5: (-5, TAIKO), 6: (-3, TAIKO), 7: (-12, MID), 9: (-6, DRUM)}}
RATE = 44100
def stem(s, c, eq, loops=3):
    ev, s.ev = s.ev, [e for e in s.ev if e[2] & 15 == c]
    with tempfile.TemporaryDirectory() as d:
        open(d + '/a.mid', 'wb').write(s.smf(loops)); s.ev = ev
        subprocess.run(['fluidsynth', '-ni', '-q', '-g', '.35', '-r', str(RATE), '-F', d + '/a.wav', SF, d + '/a.mid'], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', d + '/a.wav', '-af', eq, '-ac', '2', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, '<f4').reshape(-1, 2)
    e = np.sqrt((x[:len(x) // 4410 * 4410].reshape(-1, 4410 * 2) ** 2).mean(1)); return x / np.sqrt((e[e > e.max() * .1] ** 2).mean())   # 울리는 동안의 크기를 1로
def bake(k, s):
    used = {e[2] & 15 for e in s.ev}; assert used == set(MIX[k]), used ^ set(MIX[k])
    x = [10 ** (g / 20) * .1 * stem(s, c, eq) for c, (g, eq) in MIX[k].items()]; n = round(s.beats * 60 / s.bpm * RATE); x = sum(np.pad(a[:3 * n], ((0, max(0, 3 * n - len(a))), (0, 0))) for a in x)
    pre = 'acompressor=threshold=-18dB:ratio=2:attack=20:release=180'; run = lambda *a: subprocess.run(['ffmpeg', '-hide_banner', '-y', '-f', 'f32le', '-ar', str(RATE), '-ac', '2', '-i', '-', *a], input=x.astype('<f4').tobytes(), capture_output=True, check=True).stderr.decode()
    i = float(run('-af', pre + ',ebur128', '-f', 'null', '-').rsplit('I:', 1)[1].split('LUFS')[0])
    os.makedirs(OUT, exist_ok=True); run('-af', f'{pre},volume={-14.5 - i:.2f}dB,alimiter=limit=.89:level=0,atrim=start_sample={n}:end_sample={2 * n},asetpts=N/SR/TB', '-b:a', '160k', OUT + k + '.mp3')
    print(k, f'{n / RATE:.2f}초', os.path.getsize(OUT + k + '.mp3') // 1024, 'KB')
if __name__ == '__main__':
    for k in sys.argv[1:] or 'abc': bake(k, {'a': folk, 'b': chip, 'c': orch}[k]())
