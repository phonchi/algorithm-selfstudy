# CLAUDE.md

NSYSU MATH211 演算法課程（2027 春，教科書 CLRS 4e）的互動自學網站。純靜態 HTML，由 GitHub Pages 從 `main` 部署到 https://phonchi.github.io/algorithm-selfstudy/ ，所以推上 `main` 就等於上線。

用繁體中文回覆使用者；網站內容也用繁體中文，術語可附英文。

## 哪些檔案可以直接改

| 檔案 | 改法 |
|---|---|
| 19 個內容頁（根目錄的 `foundations.html`、`setup.html` 等） | **不要直接改**，下次重建會被覆蓋。改 `tools/body_<頁名>.html` 再重建 |
| 頁面 `<title>` | 改 `tools/rebuild_all.sh` 的 `TITLES`（唯一來源）；標題中的 `&` 要照現有寫法跳脫成 `\\&` |
| 全站樣式 | 改 `tools/extra.css`；`tools/_head.fragment` 是沿用姊妹站 ds-cpp-selfstudy 的骨架 |
| 共用 JS | `tools/_sharedjs.fragment`（quiz、鍵盤操作、`Player` 動畫、導覽）與 `tools/_tail.fragment`（程式分頁、詞彙卡） |
| 橫幅代表圖 | 改 `tools/gen_hero_art.py`，不要改 `<!-- hero-art -->` 標記之間的 SVG |
| `index.html` | 手寫，不經重建，直接改；只有橫幅由 `gen_hero_art.py` 產生 |
| `structures`、`modern`、`advanced`、`graphs1`、`graphs2`、`greedy_amortized` | 舊網址的轉址頁，保留即可，不經重建 |
| `src/<頁名>/` | 頁面範例的 Python／C++ 原始碼 |

19 頁＝課前準備 6 頁（`why_algorithms`、`setup`、`prereq_math`、`prereq_ds`、`prereq_python`、`prereq_cpp`）、授課章節 11 頁、自主學習 2 頁（`number_theory`、`strings`）。

## 重建

```bash
tools/rebuild_all.sh            # 全部 19 頁，約 1 秒
tools/rebuild_all.sh dp greedy  # 只重建指定頁
```

重建只需要 bash 和 sed，沒有隨機或時間成分：原始片段沒改時，重建後 `git status --short` 應該沒有輸出。

- **開工前**先在乾淨的工作目錄跑一次。若出現差異，代表有人直接改了產出頁，先把那些修改搬回 `tools/body_*.html`，再開始工作。
- **改完後**再跑一次，把來源和重建後的頁面放在同一個 commit。改到共用片段或 `extra.css` 時，19 頁都會變，要全部重建。

改橫幅圖時，先產圖再重建：

```bash
python3 tools/gen_hero_art.py [頁名...]   # 寫回 tools/body_*.html 與 index.html
tools/rebuild_all.sh
```

## 檢查

1. **結構檢查**：標籤平衡、每題 quiz 恰有一個正解、feedback id 不重複、JS 語法、詞彙卡 JSON。需要 Node.js。

   ```bash
   for f in tools/body_*.html; do
     p=$(basename "$f" .html); p=${p#body_}
     echo "== $p"; python3 tools/check_page.py "$p.html" "/tmp/cards_$p.json" || echo "FAILED: $p"
   done
   ```

   第二個參數是詞彙卡的**輸出檔，會被覆寫**。只想檢查時請指到 `/tmp`。

2. **範例程式**：改過 `src/` 就要實跑，C++ 用 `g++ -std=c++17 -O2`。用下列指令產生面板，再手動貼進 `tools/body_<頁名>.html`（重建不會自動同步 `src/`）。需要 `pygments`。

   ```bash
   python3 tools/gen_code_panel.py src/sorting/heapsort.py --run
   ```

   - 頁面上的程式碼和「執行輸出」都要與 `src/` 一致。
   - `src/setup/main.cpp` 和 `square.cpp` 要一起編譯；`src/setup/verify.py` 需要 notebook、matplotlib、jupyterquiz、jupytercards。
   - `src/amortized/python_list.py` 的輸出與 Python 版本有關，頁面標示的是 3.13.12。

3. **瀏覽器檢查**：打開改過的頁面，桌面和手機寬度（約 390px）各看一次。確認 console 沒有錯誤，動畫、quiz、程式分頁、詞彙卡都能操作，鍵盤也能用（Tab、Enter、空白鍵）。公式與字型來自 CDN（MathJax、Google Fonts），需要連網。

## 詞彙卡

頁面實際使用的是 `tools/body_<頁名>.html` 裡的 `const FLASHCARDS`，內容必須是合法 JSON。`data/flashcards_zh/chN.json` 是抽出來的副本，網頁不會讀它。改了授課章節或自主學習頁的詞彙卡後，用 `check_page.py` 更新副本：

```bash
python3 tools/check_page.py sorting.html data/flashcards_zh/ch3.json
```

編號：1 foundations、2 analysis、3 sorting、4 dp、5 greedy、6 graph_traversal、7 mst、8 shortest_paths、9 amortized、10 flow、11 np_approx、12 number_theory、13 strings。課前準備 6 頁沒有副本。

## 撰寫慣例

- body 片段從 `<body>` 後的第一個元素寫到頁面專屬的 `</script>`，不含 `<body>` 標籤，也不含共用 JS。
- quiz 與詞彙卡的鍵盤操作統一在 `_sharedjs.fragment` 處理，頁面不要再各自監聽。
- 橫幅 SVG 內不可用 `id`，會和頁面 JS 找的元件衝突。
- 每個演算法附 pseudocode／Python／C++ 三個分頁，Python 為預設。課堂沒講的內容標「講義補充」。
- 內容對照 CLRS 4e 的章節、圖號與定理編號；數值與圖例要能用程式或課本驗證。

## 新增一頁

要一起改的地方：`tools/body_<頁名>.html`、`rebuild_all.sh` 的 `TITLES` 和預設頁面清單、`gen_hero_art.py` 的同名函式、`TINT` 與課程地圖（含 19 頁的 assert）、`index.html` 的卡片與課程表、相鄰頁的前後章連結，以及 README。
