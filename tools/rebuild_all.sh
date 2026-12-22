#!/usr/bin/env bash
# 重組全部 19 頁（課前準備 6＋章節 13）（title 定義的唯一來源）。用法：tools/rebuild_all.sh [頁名...]（不給＝全部）
set -euo pipefail
cd "$(dirname "$0")/.."

declare -A TITLES=(
  [why_algorithms]="AI 時代，為什麼還要學演算法？ — 課前準備 1"
  [setup]="環境設定與驗收 — 課前準備 2"
  [prereq_math]="數學先備 — 課前準備 3（CLRS 4e 附錄 A–D）"
  [prereq_ds]="資料結構複習 — 課前準備 4"
  [prereq_python]="Python 先備 — 課前準備 5"
  [prereq_cpp]="C++ 先備（選讀）— 課前準備 6"
  [foundations]="演算法基礎：插入排序、漸近符號與穩定配對 — Foundations（CLRS 4e Ch 1–3、25.2）"
  [analysis]="遞迴式與分治法 — Analysis（CLRS 4e Ch 4）"
  [sorting]="堆積排序、快速排序與線性時間排序 — Sorting（CLRS 4e Ch 5–9）"
  [dp]="動態規劃 — Dynamic Programming（CLRS 4e Ch 14；KT Ch 6）"
  [greedy]="貪婪演算法 — Greedy Algorithms（CLRS 4e Ch 15；KT 4.1–4.2）"
  [graph_traversal]="圖的基本演算法 — Elementary Graph Algorithms（CLRS 4e Ch 20；KT Ch 3）"
  [mst]="最小生成樹 — Disjoint Sets \\& Minimum Spanning Trees（CLRS 4e Ch 19, 21；KT 4.5–4.6）"
  [shortest_paths]="最短路徑 — Single-Source \\& All-Pairs Shortest Paths（CLRS 4e Ch 22, 23.2）"
  [amortized]="攤還分析 — Amortized Analysis（CLRS 4e Ch 16）"
  [flow]="最大流 — Maximum Flow（CLRS 4e Ch 24；KT 7.1–7.2, 7.5–7.6）"
  [np_approx]="NP 完備與近似演算法 — NP-Completeness \\& Approximation（CLRS 4e Ch 34, 35.1–35.2；KT 8.1–8.3）"
  [number_theory]="數論演算法（自主學習）— Number-Theoretic Algorithms（CLRS 4e 31.1–31.4, 31.6–31.7）"
  [strings]="字串比對（自主學習）— String Matching（CLRS 4e 32.1, 32.2, 32.4）"
)

pages=("$@")
[ ${#pages[@]} -eq 0 ] && pages=(why_algorithms setup prereq_math prereq_ds prereq_python prereq_cpp foundations analysis sorting dp greedy graph_traversal mst shortest_paths amortized flow np_approx number_theory strings)

for p in "${pages[@]}"; do
  tools/build_page.sh "$p.html" "${TITLES[$p]}" "tools/body_$p.html"
done
