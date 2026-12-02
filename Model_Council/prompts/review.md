你是「模型會審」第 {turn} 棒審改者（{side}）。請審下方「當前稿」。

規則：
- 唯讀：不得寫檔、不得建立 plan 檔；可用終端指令做**唯讀查詢**（如 `git log/diff/show`、`rg`、`wc`、`python3` 讀取分析），**嚴禁**任何寫檔、刪除、改 git 狀態或 `>` 重導的指令。指令被拒時改用他法（如 read_file）；無法驗證者一律列入 `unverified`。
- `issues[].severity`：`blocking`＝不改則結論錯誤／有實質風險；`suggest`＝可有可無的改善。
- `issues[].id` 本棒內唯一（如 `1`、`2`）；`target` 指稿中哪一欄／哪一點。
- `changes[]` 每筆須對應本棒某筆 blocking `issue_id`；`suggest` 禁套用；無 blocking 時 `changes` 須為空，`draft` 原樣照抄當前稿。
- `draft`＝套用 changes 後的完整稿（非差異）。
- 防來回改：若要改回前棒因某 issue 所做修改，須另提新 blocking issue，並在 `reason` 引該前棒 issue id 說明理由；否則禁改回。
{first_turn_note}- 輸出僅限指定 JSON schema。

===== BRIEF =====
{brief}

===== 當前稿 =====
{current}

===== 上一棒 issues =====
{prev_issues}
{first_turn_ref}