# LocalLint

[中文](#中文) | [English](#english)

## 中文

在本機檢查資料檔、文件和程式碼裡容易漏看的問題，例如 CSV 欄數不一致、JSON 重複鍵、字幕時間重疊、Markdown 程式碼區塊沒關。只列出檔名、行號和原因，不上傳資料、不修改原檔。

支援 CSV、TSV、JSON、JSON Lines、Markdown、HTML、SRT 字幕、Python、INI 和 `.env`，完整規則用 `--list` 查看。

### 使用

需要 Python 3.10 以上，不用安裝其他套件。

    python lint.py --list
    python lint.py data.csv notes.txt
    python lint.py --json data.json
    python lint.py --only mixed_newlines notes.txt

輸出例如

    data.csv:3: [csv_duplicates] Duplicate of record starting on line 2
    data.csv:4: [csv_width] Expected 2 fields, found 1

- 規則依副檔名自動選用。用 `--only` 指定規則就不看副檔名，可重複使用。
- 檔名只有 `.env` 時沒有副檔名可判斷，請加上 `--only env_duplicates`。
- 行號從 1 開始，針對整份檔案的問題會標在第 1 行。
- `--json` 輸出由 `file`、`line`、`rule`、`message` 組成的陣列。
- 只支援 UTF-8，會把整個檔案讀進記憶體，適合中小型檔案。
- 檢查結果是建議，請自行判斷要不要改。

結束代碼：`0` 沒有問題，`1` 有發現，`2` 檔案無法讀取。

### 新增規則

在 `rules/` 加一個 Python 模組，內容包含一行 docstring、`EXTENSIONS`、逐筆產生 `(line, message)` 的 `check(text)`，以及由輸入文字和預期行號組成的 `CASES`。規則會當成 Python 程式執行，只安裝你信任的模組。送出前先跑測試

    python -m unittest -v test_rules

## English

LocalLint checks data files, documents and code for problems that are easy to miss, such as uneven CSV rows, duplicate JSON keys, overlapping subtitles and unclosed Markdown fences. It reports the file, line and reason. Nothing is uploaded and your files are never modified.

It supports CSV, TSV, JSON, JSON Lines, Markdown, HTML, SRT subtitles, Python, INI and `.env`. Run `--list` for all rules.

### Usage

Requires Python 3.10 or later. No other packages needed.

    python lint.py --list
    python lint.py data.csv notes.txt
    python lint.py --json data.json
    python lint.py --only mixed_newlines notes.txt

Sample output

    data.csv:3: [csv_duplicates] Duplicate of record starting on line 2
    data.csv:4: [csv_width] Expected 2 fields, found 1

- Rules are selected by file extension. Use `--only` (repeatable) to force specific rules regardless of extension.
- A file named just `.env` has no extension to match, so add `--only env_duplicates`.
- Line numbers start at 1. A file-wide finding points to line 1.
- `--json` prints an array of objects with `file`, `line`, `rule` and `message`.
- Input must be UTF-8. Files are read into memory, so use it with small to medium files.
- Findings are suggestions for review, not automatic edits.

Exit codes: `0` clean, `1` findings, `2` input error. Diagnostics for unreadable files go to stderr.

### Adding checks

Add a Python module in `rules/` with a one-line docstring, `EXTENSIONS`, a `check(text)` generator yielding `(line, message)`, and `CASES` pairs of input text and expected line numbers. Only install rule modules you trust, because they run as Python code. Run the tests before submitting

    python -m unittest -v test_rules
