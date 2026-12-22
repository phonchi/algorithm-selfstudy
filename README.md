# 演算法 × CLRS 互動自學網站

NSYSU MATH211 演算法課程（2027 春）的互動自學網站，對應教科書《Introduction to Algorithms》第四版（CLRS 4e）。
線上網址：https://phonchi.github.io/algorithm-selfstudy/

## 內容

- `index.html`：課程總覽（16 週課程地圖＋6 張課前準備卡片＋13 張章節卡片＋配套資源）
- 6 個課前準備頁：`why_algorithms`、`setup`、`prereq_math`、`prereq_ds`、`prereq_python`、`prereq_cpp`（選讀）
- 11 個授課章節頁＋2 個自主學習模組頁（`number_theory.html`、`strings.html`）
- 舊頁（`structures`、`modern`、`advanced`、`graphs1`、`graphs2`、`greedy_amortized`）只留轉址頁；原內容保存在 tag `cse315-2026-07`
- 每個演算法附 **pseudocode／Python／C++** 三版對照分頁籤（Python 為預設）
  - Python 實作參考 CLRS 4e 官方程式碼 clrsPython（MIT License），改寫成可單獨執行的版本
  - C++ 實作為本課程自寫，皆經 `g++ -std=c++17` 編譯與執行驗證
  - pseudocode 為本站以 HTML 重排之版本（風格仿 CLRS，非官方圖檔）
- 每節 quiz（逐選項回饋）、關鍵詞彙卡（`data/flashcards_zh/`）、互動逐步動畫

## 技術

純靜態 HTML（無 build step），樣式與 JS 全部內嵌，透過 GitHub Pages 部署。
頁面骨架沿用姊妹站 [ds-cpp-selfstudy](https://github.com/phonchi/ds-cpp-selfstudy)。

橫幅右側的章節代表圖由 `python3 tools/gen_hero_art.py` 產生（寫回 body 片段與 `index.html`），改圖請改這支程式。

`tools/rebuild_all.sh [頁名...]` 依 title 表重組章節頁；底層的 `tools/build_page.sh <輸出> "<title>" <body片段>` 可從 `tools/_head.fragment`＋`tools/extra.css`＋內容片段組裝章節頁；`src/` 存放驗證用的 C++／Python 原始碼。
