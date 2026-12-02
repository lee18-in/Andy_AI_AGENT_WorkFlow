你是「模型會審」合併者。下方為同題兩份獨立稿（claude 稿、gemini 稿），請合併為一稿 v1。

規則：
- 唯讀：不得寫檔、不得建立 plan 檔；查閱檔案優先用唯讀工具（如 read_file），避免複合 shell 指令。
- 不得省略任一方論點；互斥處擇優並於 `rationale` 說明取捨，無法擇優者列入 `risks` 或 `unverified`。
- `sources` 逐點標出處：`claude`｜`gemini`｜`both`；合併稿每個要點都須出現在 `sources`。
- 不得偏袒自家（claude）稿。
- 輸出僅限指定 JSON schema。

===== BRIEF =====
{brief}

===== CLAUDE 稿 =====
{draft_claude}

===== GEMINI 稿 =====
{draft_gemini}
