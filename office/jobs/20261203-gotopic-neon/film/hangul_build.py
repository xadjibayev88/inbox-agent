"""Neon Hangul + extra Latin capitals -> glyphs.json (tube centrelines, 10x10 grid, y down).
Jamo are laid geometrically (one bent tube per jamo, strokes joined by painted double-backs)."""
import json, math, sys
from pathlib import Path
HERE = Path(__file__).parent
G = json.load(open(sys.argv[1]))          # the demo's glyphs.json (Latin caps)

def ell(cx, cy, rx, ry, a0=-80, a1=268, st=8):
    return [[round(cx + rx * math.cos(math.radians(a)), 3), round(cy - ry * math.sin(math.radians(a)), 3)] for a in range(a0, a1 + 1, st)]

# jamo in a box (x0, y0, x1, y1) -> list of strokes
def J(ch, x0, y0, x1, y1):
    w, h = x1 - x0, y1 - y0; xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
    if ch == 'ㄱ': return [[[x0, y0], [x1, y0], [x1, y1]]]
    if ch == 'ㅋ': return [[[x0, y0], [x1, y0], [x1, y1]], [[x0 + .1 * w, ym], [x1, ym]]]
    if ch == 'ㄴ': return [[[x0, y0], [x0, y1], [x1, y1]]]
    if ch == 'ㄹ': return [[[x0, y0], [x1, y0], [x1, ym], [x0, ym], [x0, y1], [x1, y1]]]
    if ch == 'ㅁ': return [[[x0, y0 + .08 * h], [x0, y1], [x1, y1], [x1, y0], [x0 + .06 * w, y0]]]
    if ch == 'ㅂ': return [[[x0, y0], [x0, y1], [x1, y1], [x1, y0]], [[x0, ym], [x1, ym]]]
    if ch == 'ㅇ': return [ell(xm, ym, w / 2, h / 2)]
    if ch in 'ㅈㅊ':
        out = []
        if ch == 'ㅊ': out.append([[xm, y0], [xm, y0 + .2 * h]]); y0 += .3 * h; h = y1 - y0
        out += [[[x0 + .05 * w, y0], [x1 - .05 * w, y0]], [[xm, y0], [xm - .1 * w, y0 + .45 * h], [x0, y1]], [[xm - .05 * w, y0 + .42 * h], [x1, y1]]]
        return out
    if ch == 'ㅍ': return [[[x0, y0], [x1, y0]], [[x0 + .28 * w, y0], [x0 + .28 * w, y1]], [[x1 - .28 * w, y0], [x1 - .28 * w, y1]], [[x0, y1], [x1, y1]]]
    # vertical vowels: main line at x0 (box x0..x1 holds ticks)
    if ch == 'ㅣ': return [[[xm, y0], [xm, y1]]]
    if ch == 'ㅏ': return [[[x0 + .3 * w, y0], [x0 + .3 * w, y1]], [[x0 + .3 * w, ym], [x1, ym]]]
    if ch == 'ㅑ': return [[[x0 + .3 * w, y0], [x0 + .3 * w, y1]], [[x0 + .3 * w, y0 + .36 * h], [x1, y0 + .36 * h]], [[x0 + .3 * w, y0 + .64 * h], [x1, y0 + .64 * h]]]
    if ch == 'ㅓ': return [[[x1 - .3 * w, y0], [x1 - .3 * w, y1]], [[x0, ym], [x1 - .3 * w, ym]]]
    if ch == 'ㅕ': return [[[x1 - .3 * w, y0], [x1 - .3 * w, y1]], [[x0, y0 + .36 * h], [x1 - .3 * w, y0 + .36 * h]], [[x0, y0 + .64 * h], [x1 - .3 * w, y0 + .64 * h]]]
    if ch == 'ㅐ': return [[[x0 + .2 * w, y0 + .05 * h], [x0 + .2 * w, y1 - .05 * h]], [[x0 + .2 * w, ym], [x0 + .62 * w, ym]], [[x1, y0], [x1, y1]]]
    if ch == 'ㅔ': return [[[x0 + .5 * w, y0 + .05 * h], [x0 + .5 * w, y1 - .05 * h]], [[x0, ym], [x0 + .5 * w, ym]], [[x1, y0], [x1, y1]]]
    # horizontal vowels: bar across the box
    if ch == 'ㅡ': return [[[x0, ym], [x1, ym]]]
    if ch == 'ㅗ': return [[[xm, y0], [xm, y1]], [[x0, y1], [x1, y1]]]
    if ch == 'ㅜ': return [[[x0, y0], [x1, y0]], [[xm, y0], [xm, y1]]]
    raise KeyError(ch)

CHO = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ'; JUNG = 'ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ'; JONG = ' ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ'
def decomp(s):
    c = ord(s) - 0xAC00; return CHO[c // 588], JUNG[(c % 588) // 28], JONG[c % 28].strip()

def syllable(s):
    i, v, f = decomp(s); units = []
    add = lambda ch, *b: units.append(J(ch, *b))
    if v == 'ㅢ':
        add(i, 1.6, 0.8, 6.4, 4.6); add('ㅡ', 0.6, 5.2, 7.2, 6.2)
        add('ㅣ', 8.0, 0.4, 9.0, 9.6)
    elif v in 'ㅗㅜㅡ':
        if f:
            add(i, 2.0, 0.4, 8.0, 3.2)
            add(v, 0.6, 3.6 if v != 'ㅗ' else 3.4, 9.4, 5.2)
            add(f, 1.8, 6.2, 8.2, 9.6)
        else:
            add(i, 2.0, 0.6, 8.0, 5.0) if i != 'ㅇ' else add(i, 2.6, 0.6, 7.4, 5.0)
            add(v, 0.6, 5.6 if v == 'ㅜ' else 5.4, 9.4, 8.6 if v == 'ㅜ' else 8.0)
    else:
        if f:
            add(i, 0.6, 0.6, 5.0, 4.6) if i != 'ㅇ' else add(i, 0.8, 0.6, 5.0, 4.6)
            add(v, 5.4, 0.2, 9.2, 5.6)
            add(f, 1.6, 6.4, 8.4, 9.6)
        else:
            add(i, 0.6, 1.4, 5.4, 8.6) if i not in 'ㅊ' else add(i, 0.4, 0.8, 5.6, 9.0)
            add(v, 5.8, 0.4, 9.4, 9.6)
    return units

han = G['han']
for s in '편의점노래방약국치킨카페':
    han[s] = syllable(s)
lat = G['lat']
def uell(cx, cy, rx, ry, a0, a1, st=10): return ell(cx, cy, rx, ry, a0, a1, st)
lat['N'] = {'w': 5.6, 'u': [[[0, 10], [0, 0], [5.6, 10], [5.6, 0]]]}
lat['V'] = {'w': 6.0, 'u': [[[0, 0], [3.0, 10], [6.0, 0]]]}
lat['Z'] = {'w': 5.6, 'u': [[[0, 0], [5.6, 0], [0, 10], [5.6, 10]]]}
lat['X'] = {'w': 5.8, 'u': [[[0, 0], [5.8, 10]], [[5.8, 0], [0, 10]]]}
lat['U'] = {'w': 5.8, 'u': [[[0, 0], [0, 7.1]] + uell(2.9, 7.1, 2.9, 2.9, 180, 360)[1:] + [[5.8, 0]]]}
lat['Q'] = {'w': 6.2, 'u': [ell(3.1, 5, 3.1, 5, -84, 264, 6), [[3.6, 7.4], [6.4, 10.4]]]}
lat["'"] = {'w': 0.6, 'u': [[[0.5, 0], [0.1, 2.8]]]}
arcq = [[round(2.5 + 2.5 * math.cos(math.radians(a)), 3), round(2.6 - 2.4 * math.sin(math.radians(a)), 3)] for a in range(170, -61, -10)]
lat['?'] = {'w': 5.0, 'u': [arcq + [[2.5, 6.2], [2.5, 7.4]], [[2.5, 9.3], [2.5, 9.9]]]}
json.dump(G, open(HERE / 'glyphs.json', 'w'), ensure_ascii=False)
print('ok', len(han), sorted(lat))
