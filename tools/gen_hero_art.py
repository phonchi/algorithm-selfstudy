#!/usr/bin/env python3
"""產生各頁橫幅右側的代表圖，寫回 tools/body_<page>.html 與 index.html。

用法：python3 tools/gen_hero_art.py [頁名...]（不給＝全部 19 頁＋index），之後跑 tools/rebuild_all.sh。
圖例資料照各頁引用的 CLRS 4e 圖；結果（表格、樹、距離、流…）由這裡的程式算出，assert 對課本答案。
重跑會覆蓋 hero-art 標記之間的內容，請改這支程式，不要直接改標記內的 SVG。
SVG 內不可用 id（頁面 JS 會依 id 找元件）。
"""
import math, re, sys
from collections import deque
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
W, H = 480, 350
FG, DIM, FAINT = '#ffffff', 'rgba(255,255,255,.68)', 'rgba(255,255,255,.28)'
PANEL, OK, HOT, BLUE, BAD, DARK = 'rgba(255,255,255,.09)', '#2ecc71', '#f5b041', '#7cc4f0', '#ff8a7a', '#1a1a2e'
MONO = "'JetBrains Mono',monospace"
_step = 0

def key(s, step=None):
    """重點元素：進場時依序淡入（prefers-reduced-motion 時直接顯示）。"""
    global _step
    if step is None:
        _step += 1; step = _step
    return f'<g class="hk" style="animation-delay:{.25 + .09 * step:.2f}s">{s}</g>'

def T(x, y, s, size=15, fill=FG, anchor='middle', mono=False, w=500):
    f = f' font-family="{MONO}"' if mono else ''
    return f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{w}"{f} xml:space="preserve">{escape(str(s))}</text>'

def R(x, y, w, h, fill=PANEL, stroke='none', r=4, sw=1.5, extra=''):
    return f'<rect x="{x:g}" y="{y:g}" width="{w:g}" height="{h:g}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'

def L(x1, y1, x2, y2, c=FAINT, w=2, dash=''):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{c}" stroke-width="{w}"{d}/>'

def node(x, y, s, r=19, fill='#34406b', fg=FG, stroke='rgba(255,255,255,.75)', size=16):
    return f'<circle cx="{x:g}" cy="{y:g}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.8"/>' + T(x, y + size * .35, s, size, fg, w=700)

def arrow(p, q, c, w=2, r=20, bend=0, dash=''):
    """p→q 的箭頭（可彎），回傳 (svg, 曲線中點)。"""
    dx, dy = q[0] - p[0], q[1] - p[1]; d = math.hypot(dx, dy)
    cx, cy = (p[0] + q[0]) / 2 - dy / d * bend, (p[1] + q[1]) / 2 + dx / d * bend
    def off(a, b, k):
        m = math.hypot(b[0] - a[0], b[1] - a[1]); return a[0] + (b[0] - a[0]) / m * k, a[1] + (b[1] - a[1]) / m * k
    s, tip = off(p, (cx, cy), r + 1), off(q, (cx, cy), r + 2)
    base = off(tip, (cx, cy), 9)
    ux, uy = (tip[0] - base[0]) / 9, (tip[1] - base[1]) / 9
    da = f' stroke-dasharray="{dash}"' if dash else ''
    svg = (f'<path d="M{s[0]:.1f} {s[1]:.1f}Q{cx:.1f} {cy:.1f} {base[0]:.1f} {base[1]:.1f}" fill="none" stroke="{c}" stroke-width="{w}"{da}/>'
           f'<path d="M{tip[0]:.1f} {tip[1]:.1f}L{base[0] - uy * 5:.1f} {base[1] + ux * 5:.1f}L{base[0] + uy * 5:.1f} {base[1] - ux * 5:.1f}Z" fill="{c}"/>')
    return svg, ((s[0] + 2 * cx + base[0]) / 4, (s[1] + 2 * cy + base[1]) / 4)

def tag(x, y, s, fg=FG, size=14):
    w = len(str(s)) * size * .62 + 8
    return R(x - w / 2, y - size * .72, w, size * 1.44, DARK, r=5) + T(x, y + size * .36, s, size, fg, mono=True, w=600)

def cap(s): return T(W / 2, H - 8, s, 15, 'rgba(255,255,255,.86)')

# ---------------------------------------------------------------- 課前準備
def why_algorithms():
    act = [(1, 5), (4, 7), (6, 10)]
    def pick(order):
        got = []
        for a in order:
            if all(a[1] <= b[0] or b[1] <= a[0] for b in got): got.append(a)
        return got
    assert len(pick(sorted(act, key=lambda a: a[1] - a[0]))) == 1 and len(pick(sorted(act, key=lambda a: a[1]))) == 2
    bad = {27, 58, 90, 113, 151, 184}; assert len(bad) == round(200 * (1 - .9706))
    o = ''
    for i in range(200):
        x, y = 24 + i % 20 * 22.7, 16 + i // 20 * 17
        o += '' if i in bad else f'<circle cx="{x:.1f}" cy="{y}" r="4.6" fill="{OK}" opacity=".62"/>'
    o += key(''.join(f'<circle cx="{24 + i % 20 * 22.7:.1f}" cy="{16 + i // 20 * 17}" r="7.5" fill="{BAD}"/>' for i in sorted(bad)))
    o += T(24, 206, '10,000 組隨機測資，97.1% 答對', 15, DIM, 'start')
    X = lambda t: 24 + (t - 1) * 48
    for n, (s, f) in enumerate(act):
        mid = n == 1; y = 268 if mid else 228
        o += key(R(X(s), y, X(f) - X(s), 30, BAD if mid else OK, r=7) + T((X(s) + X(f)) / 2, y + 20.5, f'[{s}, {f})', 15, DARK, mono=True, w=700))
    o += T(X(7) + 14, 288, '先挑最短，只排進 1 場', 14, BAD, 'start')
    return o + cap('一組反例，就推翻「看起來都對」'), '兩百個圓點多數是綠色、六個是紅色，代表 97.1% 的隨機測資答對；下方反例中，先挑最短的活動只排進一場，最佳解是兩場'

def setup():
    o = R(8, 10, 464, 298, '#11131f', 'rgba(255,255,255,.22)', 12) + ''.join(f'<circle cx="{30 + 20 * i}" cy="32" r="6" fill="{c}"/>' for i, c in enumerate([BAD, HOT, OK])) + L(8, 52, 472, 52)
    rows = [('$ ', 'python3 --version', FG), ('', 'Python 3.13.12', DIM), ('$ ', 'python3 -m venv .venv', FG), ('$ ', 'source .venv/bin/activate', FG),
            ('(.venv) $ ', 'python -m pip install notebook …', FG), ('(.venv) $ ', 'jupyter notebook', FG)]
    for i, (p, s, c) in enumerate(rows):
        y = 88 + i * 36
        o += key(T(28, y, p, 16, OK, 'start', True, 700) + T(28 + len(p) * 9.6, y, s, 16, c, 'start', True))
    return o + R(28 + 26 * 9.6 + 4, 254, 10, 20, HOT, r=1, extra='class="hblink"') + cap('從終端機到第一個 notebook'), '終端機視窗：檢查 Python 版本、建立並啟用虛擬環境、安裝套件、啟動 Jupyter Notebook'

def prereq_math():
    n, c = 6, 40; x0, y0 = 96, 34; o = ''; cnt = 0
    for r in range(n):
        g = ''
        for k in range(n + 1):
            mine = k <= r; cnt += mine
            g += R(x0 + k * c + 2, y0 + r * c + 2, c - 4, c - 4, HOT if mine else 'rgba(124,196,240,.30)', 'none' if mine else BLUE, 5)
        o += key(g) + T(x0 - 16, y0 + r * c + 26, r + 1, 16, HOT, 'end', True, 700)
    assert cnt == n * (n + 1) // 2 == 21
    o += T(x0 + 3.5 * c, 22, 'n + 1', 16, DIM, mono=True) + T(x0 + 7 * c + 14, y0 + 3 * c + 5, 'n', 16, DIM, 'start', True)
    return o + T(W / 2, 306, '1 + 2 + ⋯ + n = n(n + 1) / 2', 20, FG, w=700) + cap('兩個階梯拼成一個長方形'), '兩個相同的階梯拼成 n 乘 n+1 的長方形，說明 1 加到 n 等於 n(n+1)/2'

def prereq_ds():
    a = [3, 7, 5, 12, 9, 2]; i = 5
    while i and a[(i - 1) // 2] > a[i]: a[i], a[(i - 1) // 2] = a[(i - 1) // 2], a[i]; i = (i - 1) // 2
    assert a == [2, 7, 3, 12, 9, 5]
    P = [(240, 34), (134, 108), (346, 108), (78, 188), (190, 188), (290, 188)]; o = ''
    for i in range(1, 6): o += L(*P[(i - 1) // 2], *P[i], 'rgba(255,255,255,.5)', 2.5)
    for i, v in enumerate(a):
        o += key(node(*P[i], v, 25, HOT if i == 0 else '#24565a', DARK if i == 0 else FG, size=20) + T(P[i][0] + 33, P[i][1] - 14, i, 13, DIM, mono=True)
                 + R(96 + i * 48, 244, 46, 42, HOT if i == 0 else PANEL, FAINT, 5) + T(119 + i * 48, 272, v, 20, DARK if i == 0 else FG, mono=True, w=700) + T(119 + i * 48, 304, i, 13, DIM, mono=True))
    return o + cap('同一個最小堆積：樹是想法，陣列是存法'), '最小堆積畫成二元樹，以及存放它的陣列 2、7、3、12、9、5'

def prereq_python():
    o = ''
    for i, (p, q) in enumerate([('for i = 1 to n', 'for i in range(1, n + 1):'), ('exchange A[i] with A[j]', 'A[i], A[j] = A[j], A[i]'), ('if x == NIL', 'if x is None:')]):
        y = 10 + i * 102
        o += R(20, y, 330, 36, PANEL, r=8) + T(36, y + 24, p, 16, DIM, 'start', True)
        o += key(f'<path d="M66 {y + 38}v9h-6l10 9 10-9h-6v-9z" fill="{HOT}"/>' + R(84, y + 46, 376, 42, '#11131f', BLUE, 8) + T(102, y + 73, q, 18, FG, 'start', True, 600))
    return o + cap('把 pseudocode 逐行讀成 Python'), '三行 CLRS pseudocode 與對應的 Python 寫法：迴圈範圍、交換兩個元素、檢查 NIL'

def prereq_cpp():
    o = T(112, 28, 'Python', 17, HOT, w=700) + T(346, 28, 'C++17', 17, BLUE, w=700)
    for i, (p, q) in enumerate([('A = [5, 2, 4]', 'vector<int> A{5, 2, 4};'), ('A.append(7)', 'A.push_back(7);'), ('len(A)', 'A.size()'), ('for x in A:', 'for (int x : A)')]):
        y = 46 + i * 66
        o += R(6, y, 190, 48, '#11131f', 'rgba(245,176,65,.7)', 9) + T(20, y + 30, p, 16, FG, 'start', True)
        o += key(T(215, y + 30, '↔', 20, DIM) + R(234, y, 242, 48, '#11131f', 'rgba(124,196,240,.8)', 9) + T(246, y + 30, q, 15.5, FG, 'start', True))
    return o + cap('你已經會的寫法，換一種語法'), 'Python 與 C++17 對照：建立陣列、附加元素、取得長度、逐一走訪'

# ---------------------------------------------------------------- 章節
def foundations():
    a = [5, 2, 4, 6, 1, 3]; rows = [(1, a[:], None)]
    for i in range(1, 6):
        k, j = a[i], i - 1
        while j >= 0 and a[j] > k: a[j + 1] = a[j]; j -= 1
        a[j + 1] = k; rows.append((i + 1, a[:], j + 1))
    assert a == [1, 2, 3, 4, 5, 6]
    o = ''
    for r, (i, s, at) in enumerate(rows):
        y = 6 + r * 52; g = T(72, y + 27, '輸入' if at is None else f'i = {i}', 15, DIM, 'end', at is not None)
        for k, v in enumerate(s):
            done = at is not None and k < i; hot = k == at
            g += R(92 + k * 60, y, 54, 42, HOT if hot else 'rgba(46,204,113,.30)' if done else PANEL, OK if done and not hot else 'none', 6) + T(119 + k * 60, y + 28, v, 20, DARK if hot else FG, mono=True, w=700)
        o += key(g)
    return o + cap('插入排序：左邊已排好的一段逐步變長'), '插入排序 5、2、4、6、1、3 的每一步，左側已排序區段逐列變長，最後排成 1 到 6'

def analysis():
    o = ''; x0, w = 14, 372
    for k in range(5):
        y, m = 12 + k * 54, 2 ** k; b = w / m; g = ''
        for i in range(m):
            g += R(x0 + i * b + 1.5, y, b - 3, 44, ['#f5b041', '#e59a4a', '#c98a63', '#9c83a0', '#7c86c4'][k], r=5)
            lab = 'n' if k == 0 else f'n/{m}'
            if k < 4: g += T(x0 + (i + .5) * b, y + 28, lab, 18 if k < 3 else 14, DARK, w=700)
        o += key(g) + L(x0 + w + 6, y + 22, x0 + w + 32, y + 22, FAINT, 2, '3 3') + T(x0 + w + 38, y + 28, 'cn', 18, FG, 'start', w=700)
    return o + T(x0 + w / 2, 302, '⋮', 20, DIM) + T(W / 2, 324, 'T(n) = 2T(n/2) + cn', 16, DIM, mono=True) + T(W / 2, 345, '每一層加起來都是 cn', 15, 'rgba(255,255,255,.86)'), '遞迴樹：n 分成兩個 n/2、四個 n/4，每一層的成本總和都是 cn'

def sorting():
    a = [2, 8, 7, 1, 3, 5, 6, 4]; b = a[:]; i = -1
    for j in range(7):
        if b[j] <= b[7]: i += 1; b[i], b[j] = b[j], b[i]
    b[i + 1], b[7] = b[7], b[i + 1]; assert b == [2, 1, 3, 4, 7, 5, 6, 8] and i + 1 == 3
    o = ''
    for arr, base, lab in ((a, 140, '分割前'), (b, 300, '分割後')):
        g = T(58, base - 34, lab, 15, DIM, 'end')
        for k, v in enumerate(arr):
            c = HOT if v == 4 else OK if v < 4 else BLUE; h = 10 + v * 13
            if base == 140 and v != 4: c = 'rgba(255,255,255,.42)'
            g += R(76 + k * 48, base - h, 40, h, c, r=5) + T(96 + k * 48, base + 17, v, 16, FG, mono=True, w=700)
        o += key(g)
    o += L(70, 140, 462, 140) + L(70, 300, 462, 300)
    o += T(144, 186, '≤ 4', 16, OK, w=700) + T(240, 226, 'pivot', 15, HOT, w=700) + T(360, 184, '> 4', 16, BLUE, w=700)
    return o + cap('PARTITION：以 4 為界，一分為二'), '快速排序分割：以 4 為 pivot，分割後小的在左、大的在右，4 已在最終位置'

def dp():
    X, Y = 'ABCBDAB', 'BDCABA'; m, n = 7, 6
    c = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(1, m + 1):
        for j in range(1, n + 1): c[i][j] = c[i-1][j-1] + 1 if X[i-1] == Y[j-1] else max(c[i-1][j], c[i][j-1])
    i, j, path, hit = m, n, [], []
    while i and j:
        path.append((i, j))
        if X[i-1] == Y[j-1]: hit.append((i, j)); i -= 1; j -= 1
        elif c[i-1][j] >= c[i][j-1]: i -= 1
        else: j -= 1
    lcs = ''.join(X[i-1] for i, _ in reversed(hit)); assert lcs == 'BCBA' and c[m][n] == 4
    cw, ch, x0, y0 = 50, 34, 74, 34; o = ''
    for j in range(n): o += T(x0 + (j + 1.5) * cw, 24, Y[j], 18, HOT if any(q == j + 1 for _, q in hit) else DIM, mono=True, w=700)
    for i in range(m): o += T(x0 - 20, y0 + (i + 1.5) * ch + 6, X[i], 18, HOT if any(p == i + 1 for p, _ in hit) else DIM, mono=True, w=700)
    for i in range(m + 1):
        for j in range(n + 1):
            on, h = (i, j) in path, (i, j) in hit
            g = R(x0 + j * cw + 1.5, y0 + i * ch + 1.5, cw - 3, ch - 3, HOT if h else 'rgba(245,176,65,.34)' if on else PANEL, r=4) + T(x0 + (j + .5) * cw, y0 + i * ch + 23, c[i][j], 17, DARK if h else FG if on else DIM, mono=True, w=700 if on else 500)
            o += key(g, m + n - i - j) if on else g
    return o + cap('LCS 表格：沿著路徑回溯，得到 BCBA'), 'ABCBDAB 與 BDCABA 的最長共同子序列表格，從右下角 4 回溯出 BCBA'

def greedy():
    S = [1, 3, 0, 5, 3, 5, 6, 7, 8, 2, 12]; F = [4, 5, 6, 7, 9, 9, 10, 11, 12, 14, 16]; sel, k = [], 0
    for i in range(11):
        if S[i] >= k: sel.append(i); k = F[i]
    assert sel == [0, 3, 7, 10]
    X = lambda t: 44 + t * 26.4; o = ''
    for t in range(0, 17, 4): o += L(X(t), 8, X(t), 292, 'rgba(255,255,255,.16)', 1) + T(X(t), 310, t, 14, DIM, mono=True)
    for i in range(11):
        y = 10 + i * 25.5; on = i in sel
        g = R(X(S[i]), y, X(F[i]) - X(S[i]), 20, OK if on else 'rgba(255,255,255,.20)', r=6) + T(34, y + 15.5, f'a{i + 1}', 14, OK if on else DIM, 'end', True, 700 if on else 500)
        o += key(g) if on else g
    return o + cap('每次選最早結束的活動：a1、a4、a8、a11'), '十一個活動的時間軸，貪婪法選出 a1、a4、a8、a11 四個互不衝突的活動'

def graph_traversal():
    G = dict(r='stw', s='ruv', t='ru', u='sty', v='swy', w='rvxz', x='wyz', y='uvx', z='wx'); d, tree, q = {'s': 0}, set(), deque('s')
    while q:
        u = q.popleft()
        for v in G[u]:
            if v not in d: d[v] = d[u] + 1; tree.add(frozenset(u + v)); q.append(v)
    assert d == dict(s=0, r=1, u=1, v=1, t=2, w=2, y=2, x=3, z=3)
    P = {'s': (60, 160)}
    for c, col in enumerate(['ruv', 'twy', 'zx']):
        for i, v in enumerate(col): P[v] = (180 + c * 120, (70, 160, 250)[i] if len(col) == 3 else (110, 215)[i])
    C = [HOT, '#e58e73', '#b47fc4', '#6f8fe0']; o = ''
    for c in range(4): o += R(18 + c * 120, 8, 84, 292, 'rgba(255,255,255,.07)', r=14) + T(60 + c * 120, 32, f'd = {c}', 15, C[c], mono=True, w=700)
    es = sorted({tuple(sorted(u + v)) for u in G for v in G[u]})
    for e in es:
        if frozenset(e) not in tree: o += L(*P[e[0]], *P[e[1]], 'rgba(255,255,255,.38)', 1.8, '5 5')
    for c in range(1, 4): o += key(''.join(L(*P[u], *P[v], FG, 3.2) for u, v in es if frozenset(u + v) in tree and max(d[u], d[v]) == c), c * 2)
    for v in 'srutvwyxz': o += key(node(*P[v], v, 22, C[d[v]], DARK, size=19), d[v] * 2 + 1)
    return o + cap('BFS：從 s 出發，一層一層向外'), '從 s 出發的廣度優先搜尋，九個頂點依距離 0 到 3 分成四層，粗線是廣度優先樹'

def mst():
    P0 = dict(a=(110, 167), b=(232, 45), c=(473, 45), d=(714, 45), e=(836, 167), f=(714, 287), g=(473, 287), h=(232, 287), i=(352, 167))
    P = {v: (30 + (x - 110) * .578, 48 + (y - 45) * .87) for v, (x, y) in P0.items()}
    E = [('ab', 4), ('bc', 8), ('ah', 8), ('bh', 11), ('cd', 7), ('cf', 4), ('ci', 2), ('de', 9), ('df', 14), ('ef', 10), ('fg', 2), ('gh', 1), ('gi', 6), ('hi', 7)]
    p = {v: v for v in P}; find = lambda v: v if p[v] == v else find(p[v]); A = []
    for e, w in sorted(E, key=lambda t: t[1]):
        a, b = find(e[0]), find(e[1])
        if a != b: p[a] = b; A.append(e)
    tot = sum(w for e, w in E if e in A); assert len(A) == 8 and tot == 37 and 'bc' in A  # 與頁內圖 21.1 選同一棵
    o = ''; labs = ''
    for e, w in E:
        if e not in A: o += L(*P[e[0]], *P[e[1]], 'rgba(255,255,255,.32)', 2)
    for e in A: o += key(L(*P[e[0]], *P[e[1]], OK, 6))
    for e, w in E:
        k = .4 if e in ('cf', 'bh') else .5
        labs += tag(P[e[0]][0] * (1 - k) + P[e[1]][0] * k, P[e[0]][1] * (1 - k) + P[e[1]][1] * k, w, OK if e in A else DIM)
    return o + labs + ''.join(node(*P[v], v, 20, '#f4fff8', DARK, size=18) for v in P) + cap('最小生成樹：8 條邊連起 9 個頂點，總權重 37'), '九個頂點的帶權圖，粗綠線標出總權重 37 的最小生成樹'

def shortest_paths():
    P = dict(s=(44, 160), t=(190, 58), x=(424, 58), y=(190, 262), z=(424, 262))
    E = [('s','t',10),('s','y',5),('t','x',1),('t','y',2),('x','z',4),('y','t',3),('y','x',9),('y','z',2),('z','s',7),('z','x',6)]
    d, pi, Q = {v: 0 if v == 's' else 99 for v in P}, {}, set(P)
    while Q:
        u = min(Q, key=d.get); Q.remove(u)
        for a, b, w in E:
            if a == u and d[u] + w < d[b]: d[b] = d[u] + w; pi[b] = u
    assert d == dict(s=0, t=8, x=9, y=5, z=7)
    pairs = {(a, b) for a, b, _ in E}; o = hot = lab = ''
    for a, b, w in E:
        on = pi.get(b) == a; s, m = arrow(P[a], P[b], HOT if on else 'rgba(255,255,255,.42)', 4 if on else 1.8, 26, 24 if (b, a) in pairs else 0)
        if (a, b) == ('y', 'x'): m = (P['y'][0] * .32 + P['x'][0] * .68, P['y'][1] * .32 + P['x'][1] * .68)
        if (a, b) == ('z', 's'): m = (P['z'][0] * .36 + P['s'][0] * .64, P['z'][1] * .36 + P['s'][1] * .64)
        if on: hot += key(s)
        else: o += s
        lab += tag(*m, w, HOT if on else DIM)
    for v, (x, y) in P.items():
        o_ = node(x, y, d[v], 26, HOT if v == 's' else '#fff6e6', DARK, size=22)
        lab += key(o_) + T(x + (0 if v != 's' else -2), y - 34 if y < 200 else y + 44, v, 17, FG, w=700)
    return o + hot + lab + cap('Dijkstra：圈內是從 s 出發的最短距離'), 'Dijkstra 演算法的結果：s 到 t、x、y、z 的最短距離是 8、9、5、7，粗線是最短路徑樹'

def amortized():
    size = num = tot = 0; cost = []
    for _ in range(17):
        c = 1
        if size == 0: size = 1
        elif num == size: c += num; size *= 2
        num += 1; cost.append(c); tot += c
    assert cost == [1, 2, 3, 1, 5, 1, 1, 1, 9, 1, 1, 1, 1, 1, 1, 1, 17] and tot <= 3 * 17
    u, base = 15.6, 296; o = ''
    for i, c in enumerate(cost):
        x = 34 + i * 25.6
        o += R(x, base - u, 19, u - 1, BLUE, r=2)
        if c > 1: o += key(''.join(R(x, base - u * (k + 1), 19, u - 2, HOT, r=2) for k in range(1, c)) + (T(x + 9.5, base - u * c - 7, c, 15, HOT, mono=True, w=700) if c > 3 else '') if c < 17 else ''.join(R(x, base - u * (k + 1), 19, u - 2, HOT, r=2) for k in range(1, c)) + T(x - 8, base - u * c + 16, c, 15, HOT, 'end', True, 700))
        if i % 4 == 0: o += T(x + 9.5, 314, i + 1, 13, DIM, mono=True)
    o += L(28, base, 472, base, FAINT) + key(L(28, base - 3 * u, 472, base - 3 * u, OK, 3, '8 5') + T(36, base - 3 * u - 34, '攤還成本 3', 17, OK, 'start', w=700), 9)
    o += R(36, 22, 13, 13, HOT, r=2) + T(56, 34, '搬移舊元素', 14, DIM, 'start') + R(36, 46, 13, 13, BLUE, r=2) + T(56, 58, '插入新元素', 14, DIM, 'start')
    return o + cap('動態表格：偶爾很貴，平均仍是常數'), '動態表格連續插入 17 次的成本，第 2、3、5、9、17 次因搬移而變高，攤還成本 3 以虛線表示'

def flow():
    P = dict(s=(34, 160), v1=(158, 62), v2=(158, 258), v3=(322, 62), v4=(322, 258), t=(446, 160))
    E = {('s','v1'):16,('s','v2'):13,('v2','v1'):4,('v1','v3'):12,('v3','v2'):9,('v2','v4'):14,('v4','v3'):7,('v3','t'):20,('v4','t'):4}
    f = dict.fromkeys(E, 0); res = lambda a, b: E[a, b] - f[a, b] if (a, b) in E else f.get((b, a), 0)
    while True:
        pi, q = {'s': None}, deque(['s'])
        while q:
            a = q.popleft()
            for b in P:
                if b not in pi and res(a, b) > 0: pi[b] = a; q.append(b)
        if 't' not in pi: break
        path, b = [], 't'
        while pi[b]: path.append((pi[b], b)); b = pi[b]
        k = min(res(*e) for e in path)
        for a, b in path:
            if (a, b) in E: f[a, b] += k
            else: f[b, a] -= k
    val = f['s','v1'] + f['s','v2']; cut = [e for e in E if e[0] in pi and e[1] not in pi]
    assert val == 23 == sum(E[e] for e in cut) and set(pi) == {'s', 'v1', 'v2', 'v4'}
    for v in ('v1', 'v2', 'v3', 'v4'): assert sum(f[e] for e in E if e[1] == v) == sum(f[e] for e in E if e[0] == v)
    o = f'<path d="M240 8C240 120 296 158 344 178S392 260 392 308" fill="none" stroke="{HOT}" stroke-width="3" stroke-dasharray="9 7"/>'
    o += T(228, 28, 'S', 20, HOT, 'end', w=700) + T(254, 28, 'T', 20, HOT, 'start', w=700); lab = ''
    for (a, b), c in E.items():
        v = f[a, b]; hot = (a, b) in cut
        s, m = arrow(P[a], P[b], HOT if hot else BLUE if v else FAINT, 1.8 + v * .34, 23)
        o += key(s) if v else s
        if (a, b) == ('v1', 'v3'): m = (m[0] - 32, m[1])
        if (a, b) == ('v3', 'v2'): m = (m[0] - 26, m[1] + 31)
        if (a, b) == ('v4', 'v3'): m = (m[0], m[1] + 26)
        if (a, b) == ('v4', 't'): m = (m[0] - 14, m[1] + 12)
        lab += tag(*m, f'{v}/{c}', HOT if hot else FG if v else DIM)
    for v, (x, y) in P.items(): lab += node(x, y, v, 22, '#dff1fb' if v in pi else '#ffe3b5', DARK, size=17)
    return o + lab + cap('最大流 23 ＝ 最小割 ' + ' ＋ '.join(str(E[e]) for e in cut)), '流網路的最大流 23，虛線標出容量同為 23 的最小割'

def np_approx():
    el = lambda x, y, a, b, f, s: f'<ellipse cx="{x}" cy="{y}" rx="{a}" ry="{b}" fill="{f}" stroke="{s}" stroke-width="2.5"/>'
    o = el(240, 162, 232, 152, 'rgba(255,255,255,.07)', 'rgba(255,255,255,.6)') + T(240, 40, 'NP', 24, FG, w=700)
    o += el(118, 176, 88, 92, 'rgba(46,204,113,.20)', OK) + T(118, 116, 'P', 23, OK, w=700)
    for i, s in enumerate(['排序', '最短路徑', '最大流']): o += T(118, 156 + i * 34, s, 16)
    o += el(340, 176, 112, 108, 'rgba(255,138,122,.17)', BAD) + T(340, 96, 'NP-complete', 17, BAD, w=700)
    N = [('CIRCUIT-SAT', 340, 128), ('CLIQUE', 340, 174), ('VERTEX-COVER', 340, 220), ('TSP', 340, 262)]
    for i, (s, x, y) in enumerate(N):
        if i: o += key(L(x, N[i-1][2] + 7, x, y - 24, HOT, 2.2, '4 3') + f'<path d="M{x} {y - 16}l-5 -9h10z" fill="{HOT}"/>')
        o += T(x, y + 2, s, 15, FG, mono=True, w=600)
    return o + cap('若 P ≠ NP 的樣子；虛線箭頭省略了中間的化約'), '假設 P 不等於 NP 的範圍圖：NP 內有 P 與 NP-complete，後者由 CIRCUIT-SAT 一路化約到 CLIQUE、VERTEX-COVER 與 TSP'

def number_theory():
    m, g = 13, 2; seq = [pow(g, k, m) for k in range(m)]; assert sorted(seq[:-1]) == list(range(1, m)) and seq[-1] == 1
    pt = lambda k, r=128: (240 + r * math.sin(2 * math.pi * k / m), 158 - r * math.cos(2 * math.pi * k / m))
    o = f'<circle cx="240" cy="158" r="128" fill="rgba(255,255,255,.05)" stroke="{FAINT}" stroke-width="2"/>'
    for k in range(m - 1): o += key(arrow(pt(seq[k]), pt(seq[k + 1]), HOT if k % 2 == 0 else BLUE, 2.4, 19)[0])
    for k in range(m): o += node(*pt(k), k, 18, '#5b5f7a' if k == 0 else HOT if k == 1 else '#eef3ff', FG if k == 0 else DARK, size=16)
    return o + cap('不斷乘以 2（mod 13）：走遍 1 到 12，再回到 1'), '模 13 的時鐘盤，從 1 開始不斷乘以 2，箭頭依序走過 1 到 12 後回到 1'

def strings():
    T_, P = 'bacbababaabcbab', 'ababaca'; pi, k = [0] * 7, 0
    for q in range(1, 7):
        while k and P[k] != P[q]: k = pi[k - 1]
        k += P[k] == P[q]; pi[q] = k
    assert pi == [0, 0, 1, 2, 3, 0, 1]
    s = 4; q = next(j for j in range(7) if P[j] != T_[s + j]); assert q == 5; s2 = s + q - pi[q - 1]; assert s2 == 6
    assert P[3] != T_[s2 + 3] and P[:3] == T_[s2:s2 + 3]
    c, x0 = 30.6, 10; o = T(x0, 28, 'T', 18, DIM, 'start', True, 700); cell = lambda i, y, ch, f, fg: R(x0 + i * c + 1, y, c - 2, 36, f, r=5) + T(x0 + (i + .5) * c, y + 25, ch, 19, fg, mono=True, w=700)
    for i, ch in enumerate(T_): o += cell(i, 38, ch, PANEL, FG)
    o += T(x0, 112, f'P，位移 s = {s}', 15, DIM, 'start') + key(''.join(cell(s + j, 92, ch, OK if j < q else BAD if j == q else PANEL, DARK if j <= q else DIM) for j, ch in enumerate(P)))
    o += T(x0 + (s + q + .5) * c, 146, '✕', 17, BAD, w=700)
    o += key(f'<path d="M{x0 + s * c + 15:.1f} 138C{x0 + s * c + 15:.1f} 184 {x0 + s2 * c + 15:.1f} 150 {x0 + s2 * c + 15:.1f} 190" fill="none" stroke="{HOT}" stroke-width="3"/><path d="M{x0 + s2 * c + 15:.1f} 200l-6 -11h12z" fill="{HOT}"/>' + T(x0 + s2 * c + 34, 182, f'右移 q − π[q] = {q} − {pi[q-1]} = {s2 - s}', 16, HOT, 'start', w=700))
    o += T(x0, 226, f'P，位移 s = {s2}', 15, DIM, 'start') + key(''.join(cell(s2 + j, 206, ch, 'rgba(46,204,113,.42)' if j < 3 else PANEL, FG if j < 3 else DIM) for j, ch in enumerate(P)))
    o += L(x0 + s2 * c + 2, 252, x0 + (s2 + 3) * c - 2, 252, OK, 3) + T(x0 + (s2 + 1.5) * c, 274, '這 3 個字元不用重比', 15, OK, w=700)
    return o + cap('KMP：用已經比對過的部分決定移多遠'), 'KMP 字串比對：位移 4 時比對五個字元後失敗，依前綴函數右移 2 格，前三個字元不用重比'

def index():
    """課程地圖：每個圓點都是連結；DOM 順序＝Tab 順序。"""
    PREP = [('why_algorithms', '為什麼學'), ('setup', '環境'), ('prereq_math', '數學'), ('prereq_ds', '資料結構'), ('prereq_python', 'Python'), ('prereq_cpp', 'C++')]
    CH = [('foundations', '基礎', HOT), ('analysis', '分治', HOT), ('sorting', '排序', HOT), ('dp', '動態規劃', OK), ('greedy', '貪婪', OK), ('graph_traversal', '圖的走訪', BLUE),
          ('mst', '最小生成樹', BLUE), ('shortest_paths', '最短路徑', BLUE), ('amortized', '攤還', OK), ('flow', '最大流', BLUE), ('np_approx', 'NP', BAD)]
    FLEX = [('number_theory', '數論'), ('strings', '字串')]
    seen = []
    def link(page, name, code, label, x, y, r, c, dy, w, fs):
        seen.append(page)
        assert (ROOT / f'{page}.html').exists()
        return key(f'<a class="map-node" href="{page}.html" aria-label="{name}：{label}">' + R(x - w / 2, y - r - 7, w, r + dy + 16, 'transparent')
                   + f'<circle class="ring" cx="{x:g}" cy="{y}" r="{r + 6}" fill="none" stroke="#fff" stroke-width="3"/>'
                   + node(x, y, code, r, c, DARK, '#fff', 19 if r > 22 else 16) + T(x, y + dy, label, fs, FG, w=600) + '</a>', len(seen) * .35)
    o = R(1, 1, 478, 102, 'rgba(255,255,255,.09)', r=14) + T(14, 20, '課前準備', 13, DIM, 'start') + R(288, 296, 191, 103, 'rgba(255,255,255,.09)', r=14) + T(302, 315, '自主學習', 13, DIM, 'start')
    o += '<path d="M54 142H426C486 142 486 238 426 238H54C-6 238 -6 334 54 334H232" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="4" stroke-dasharray="2 10" stroke-linecap="round"/>'
    for i, (g, n) in enumerate(PREP): o += link(g, f'課前準備 {i + 1}', f'P{i + 1}', n, 47 + i * 77.2, 50, 20, '#e8ecf5', 40, 76, 15)
    XY = [(54 + i * 124, 142) for i in range(4)] + [(426 - i * 124, 238) for i in range(4)] + [(54 + i * 89, 334) for i in range(3)]
    for i, ((g, n, c), (x, y)) in enumerate(zip(CH, XY)): o += link(g, f'第 {i + 1:02d} 章', f'{i + 1:02d}', n, x, y, 26, c, 47, 88, 16)
    for i, (g, n) in enumerate(FLEX): o += link(g, f'自主學習 {"AB"[i]}', 'AB'[i], n, 340 + i * 88, 346, 20, '#d9c2f0', 40, 84, 15)
    assert len(seen) == len(set(seen)) == 19
    return o, '課程地圖：點選進入各頁'

# 每頁底色：由站上的深墨色漸變到該頁主色
TINT = dict(why_algorithms=('#472a4c', '#7a3344'), setup=('#263449', '#3b5068'), prereq_math=('#26416f', '#2f6690'), prereq_ds=('#1c4a52', '#1f6b62'),
    prereq_python=('#24497a', '#75601f'), prereq_cpp=('#25356e', '#30609c'), foundations=('#2c3e7a', '#1a6b4a'), analysis=('#4b3260', '#8a4a35'),
    sorting=('#1f4a6b', '#17705f'), dp=('#5a3428', '#7d5320'), greedy=('#1f5140', '#4b6b22'), graph_traversal=('#33306e', '#6b3a78'), mst=('#174a3c', '#1f7350'),
    shortest_paths=('#5b2f3c', '#8a4a24'), amortized=('#1d4660', '#2a5f86'), flow=('#173f6b', '#13707f'), np_approx=('#4c2340', '#7d2c3c'),
    number_theory=('#2e2f66', '#4a4391'), strings=('#1d4d4a', '#3c6a3a'), index=('#1a6b4a', '#24406b'))

def main():
    global _step
    out = {}
    for n in sys.argv[1:] or TINT:
        _step = 0; art, label = globals()[n](); a, b = TINT[n]
        assert ' id=' not in art
        f = ROOT / ('index.html' if n == 'index' else f'tools/body_{n}.html'); s = f.read_text()
        s = re.sub(r'\n?<!-- hero-art -->.*?<!-- /hero-art -->', '', s, flags=re.S)
        s, k = re.subn(r'<div class="hero(?: has-art)?"( id="top")?(?: style="[^"]*")?>', lambda m: f'<div class="hero has-art"{m[1] or ""} style="--hero-a:{a};--hero-b:{b}">', s); assert k == 1, n
        # 關鍵詞與章節號各自成塊，換行時不會斷在詞中間
        def blocks(m):
            t = re.sub(r'</?span[^>]*>', '', m[2])
            parts = re.split(r'(?<=｜)|(?<= · )', t) if 'big' in m[1] else re.split(r'(?=（CLRS)', t)
            return m[1] + (''.join(f'<span class="nb">{x}</span>' for x in parts) if len(parts) > 1 else t) + '</div>'
        s = re.sub(r'(<div class="(?:big-formula|subtitle)">)(.*?)</div>', blocks, s, count=2, flags=re.S)
        # 放在 hero-content 之後：手機上圖排在標題下方
        i = s.index('<div class="hero-content">'); depth = 0
        for m in re.finditer(r'<div\b|</div>', s[i:]):
            depth += 1 if m[0] != '</div>' else -1
            if depth == 0: i += m.end(); break
        svg = f'\n<!-- hero-art --><svg class="hero-art" viewBox="0 0 {W} {400 if n == 'index' else H}" role="{'group' if n == 'index' else 'img'}" aria-label="{escape(label)}">{art}</svg><!-- /hero-art -->'
        out[f] = s[:i] + svg + s[i:]
    for f, s in out.items(): f.write_text(s)   # 全部算完才寫
    print('hero art:', len(out), 'files')

if __name__ == '__main__': main()
