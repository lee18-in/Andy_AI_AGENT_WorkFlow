# LLM_MEMORY.md — 工作記憶(agent 讀寫;規則見 AGENTS.md,勿在此重複)

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

## A. 目前狀態(每次交接必更新)

- 目前階段: plan
- 最後更新: 2026-12-02 09:46 / 當時階段: plan
- 交接基準 commit: d0c0593 [plan] Model_Council 記錄他倉審閱紀錄已寫入（user 1A 2A）
  (接手時填,工作期間不再更動;HEAD 領先本欄屬正常。禁止改填本次 commit hash,見 AGENTS.md §2)
- 進行中任務: 4A 全數完成；他倉 `ko-cli`／`CLI_IDE_Setting` 補件已審結通過；未切 `[build]`
- 阻塞點: 無

## B. 規劃(規劃階段 [plan] 專屬區;狀態: 草稿 | 已定案)

### B0. 目標與角色(草稿，2026-12-02 08:40 依 D1～D4＋CLI 實查重構；08:58 依 D5～D8 修訂；09:01 依 user 改裁 D8 重寫流程)

- 目標: 一題由 Claude、Gemini 兩中型模型先各自盲抽、C 合併成一稿，再接力審改至雙方無異議；結論寫回現有工作流。D2 修憲生效後，同機制兼作 §2.1 commit 審閱。
- 角色:
  - **主 session**: 任一互動工具；寫 brief、啟動 script、把 final 寫回目標倉記憶、commit。**唯一可寫 repo 者**；**不**分發、**不**合併。
  - **C(Claude 側)**: `claude -p`(Claude 訂閱，D4)。
  - **A(Gemini 側)**: `agy -p` 僅 Gemini 4 系模型(D4；禁經 `agy` 呼 Claude)。
  - **合併者**: 固定 C(D3＋D5)。
  - **本地 Qwen**: 暫不納入(D6)；雙雲跑通後再議。
- 分發/接力/停止判定/計數一律 script(零 token、確定性)，**禁**用模型分發。

### B0.1 流程(D8)

```
0. brief   主 session: 讀目標倉三檔 → brief.md(題目/限制/驗收標準/相關 file；審閱或改稿時附既有稿)
1. 盲抽    script 平行: A、C 各出 draft(互不看)
2. 合併    C 讀雙稿 → v1(注明各點取自哪方)
3. 接力    A 審改 → C 審改 → A 審改 → C 審改 …(1 輪＝A＋C 各 1 棒)
4. 停止    script 讀 JSON:
           - 無異議＝當棒 blocking==0 **且** changes 為空(suggest 只列不套用，彙入 final 交 user)
           - 連續 2 棒(A、C 各 1)無異議 → 收斂，當棒稿＝終稿
           - 滿 3 輪(6 棒)仍未收斂 → 停，未解 blocking 列表交 user 裁決，**禁**自行再跑
5. final   script 組 final.json/final.md(終稿＋全 issue 紀錄＋未解分歧)；不呼模型
6. 寫回    主 session 摘要寫目標倉 LLM_MEMORY〈B〉；user 拍板〈已定案〉→ [build]
7. 審閱模式(D2，修憲後才啟用): brief 附 `git diff <基準>..HEAD`，終稿判 pass/fail，主 session 記錄
```

- 防來回改: 改回對方前棒因某 issue 所做修改，**須**提新 blocking issue 並引該 issue id 說明，否則禁改回。
- 輸入瘦身: 每棒只給 brief＋當前稿＋上一棒 issues；全歷史由 script 存 `/tmp/council/<題目id>/`，僅組 final 時用。
- 每棒獨立 context: script 每棒新起 `claude -p`/`agy -p` 程序，**禁**用 `--continue`/`--resume` 等接續旗標。
- 主 session 只讀 `final.md`，**禁**讀中間各棒 JSON(防主 context 膨脹)。
- 附件門檻(暫定，build 實測後調): brief 附 diff/file 合計 > 50 KB → 改附 `git diff --stat`＋相關 hunk 摘要＋file path 清單，模型需全文自行唯讀查閱。
- 呼叫量: 最少 5 次(2 抽＋1 合＋2 棒)；上限 9 次(2＋1＋6)。僅架構設計、難解 bug、審閱用，小修禁開。

### B0.2 輸出契約

- **模型輸出（3 份 JSON schema，經 `--json-schema` 強制；驗證失敗＝該呼叫失敗）**：
  - `draft`: `{conclusion, rationale[], risks[], unverified[]}`
  - `merge`(C 合併 v1): 同 `draft` 加 `sources:[{point, from: claude|gemini|both}]`
  - `review`(每棒審改): `{issues:[{id, severity: blocking|suggest, target, reason}], changes:[{issue_id, change}], draft:{同 draft}}`；每筆 change **須**對應 blocking `issue_id`；`suggest` **禁**套用；無 blocking **禁**改稿。
- **script 組裝（不呼模型）**：
  - `final.json`: `{status: converged|unresolved|degraded, rounds, final_draft:{同 draft}, sources[], issues_log[], unresolved_blocking[], suggestions[]}`，並同步渲染可讀 `final.md` 供主 session 讀。
  - 停止判定看連續 2 棒 `blocking==0` 且 `changes` 空。

### B0.3 執行環境

- CLI 旗標(實查，實效未驗): `claude -p --model <id> --permission-mode plan --output-format json --json-schema <s>`；`agy -p --model <id> --mode plan --output-format json --json-schema <s> --print-timeout <dur>`。
- 中間產物: repo 外 `/tmp/council/<題目id>/`(§2 temp 規則)，合併寫回後刪；僅記憶摘要進 commit。
- 失敗處理: 單側逾時/額度耗盡/schema 失敗 → 重試 1 次，仍敗則降級單側並於 final 標 `degraded`，**禁**靜默當雙方共識。
- 長時任務可用 tmux(`cli`)，session 名**禁**撞 `llm-server`/`comfyui`/`pure-llm-guard`。
- script 慣例: 入口 `council.sh`(POSIX sh，守 macOS Bash 3.2 禁忌)，JSON 處理 `python3` stdlib；參照母倉 `skills/` 既有結構。
- 本地 Qwen 日後納入時限制(引自 `MAC/`): 桌面登入 KV 保守檔(`35b` ≤81920、`27b` ≤65536)、Claude Code 直連嚴禁 `auto` 權限模式、`MAX_OUTPUT_TOKENS=8192`。

### B0.4 憲法相容

- 中型模型一律 plan/唯讀模式；只有主 session 寫檔與 commit，hook 與 §1 階段權限原樣適用。
- D2 修憲生效前: 會審＝草稿互審，**不等於** §2.1；build 後仍需 new session 審。
- 不違 D40(否決 `[審]` 理由＝與 §2.1 雙份維護)；D2 修憲時須一併處理 `agent-council` 與 §2.1 條文單一真相源。

### B0.5 風險

1. `--mode plan`/`--permission-mode plan` 是否真擋寫檔未驗 → build 首項實測，不擋則改 `--sandbox`／唯讀 dir。
2. 訂閱額度與限流未量測；`agy` 內 Claude 額度少(D4 已迴避)。
3. C 合併偏袒自家稿／定調 → 合併須注明各點出處(`sources`)，A 首棒專查被漏掉的 A 稿要點。

### B0.6 待 user 決定

（前項已全數裁定 → D1～D8 與 B2 第 1 項 4A；目前無待決項）

### B1. 架構決策(已定案後鎖定,建置/維運階段不得改)

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|
| D1 | 封裝為第 3 支 skill `agent-council`(`[會審]` 觸發＋`council.sh`)，置母倉 `skills/`(落地位置待 build 前確認) | 各倉共用、可寫 test；代價＝skill 清單常駐 token | 已定案(user 2026-12-02 選 1A) |
| D2 | 會審(user 觸發＋跨模型＋全新 context)可兼作 §2.1 審閱 | 省另開 session；**須先修憲**(見 B0.4)，修憲生效前不得使用 | 已定案(user 2026-12-02 選 2B)，待修憲 |
| D3 | 最終合併由中型模型之一負責，非堪用模型 | 品質優先，接受每題多 1 次額度 | 已定案(user 2026-12-02 選 3B) |
| D4 | 雙 CLI 分流串接: Claude 側一律 `claude -p`(Claude 訂閱)；Gemini 側 `agy -p` **僅選 Gemini 模型**，禁經 `agy` 呼 Claude 模型；稿件由 script 落檔互傳 | user 2026-12-02 告知 `agy` 內 Claude 額度很少 | 已定案(user 2026-12-02) |
| D5 | 合併者固定 Claude 側(`claude -p`)；第 2 步合併 prompt 須於 `sources` 逐點標註出處(`claude|gemini|both`)、不得省略任一方論點（issue 紀錄與未解分歧由後續接力與 script 組裝的 `final` 保留） | Claude 訂閱額度穩、判準一致；偏袒風險由 `sources` 標出處＋A 首棒查漏抑制 | 已定案(user 2026-12-02 選 1A；09:14 選 1A 對齊 D8) |
| D6 | 本地 Qwen 暫不納入會審 | 先跑通雙雲，降低複雜度與 mini KV 限制干擾 | 已定案(user 2026-12-02 選 2A) |
| D7 | 原型先做於本 dir(`Model_Council/`)，穩定後依 D1 搬母倉 `skills/agent-council/`(搬遷需 user 授權＋母倉待審先處理) | 不碰母倉未結待審；代價＝最後搬一次 | 已定案(user 2026-12-02 選 3A) |
| D8 | 會審單一流程: A、C 盲抽 → C 合併 v1 → A/C 交替審改；連續 2 棒(雙方各 1)無 blocking 即收斂；無異議＝無 blocking 且未改稿(suggest 只列不套用)；改回對方修改須新 blocking；每棒只給當前稿＋上棒 issues；滿 3 輪(6 棒)未過則停並交 user 裁決(B0.1) | 雙稿保留多樣性、C 合併後單稿好追；上限防無限互審、卡關交真人 | 已定案(user 2026-12-02 09:01 改裁＋09:03 選 1A 補 3 規則；原 08:58 2A 雙模式作廢) |

### B2. 短期目標(本週)

- [x] 4A 執行（2026-12-02 完成）: ①母倉／`CLI_IDE_Setting`／`MAC` 三處待審全通過 ②D2 寫入母倉 `修憲提案.md`（`e21120f`）③`ko-cli` 拆立獨立私有倉 `lee18-in/ko-cli`（`5ad0324`）並於 `ko-cli`／`CLI_IDE_Setting`／`MAC` 完成反向登記
- [ ] user 切 [build] 後開工(首項 CLI 實測)
- [ ] 實測 CLI: plan 模式擋寫檔、`--json-schema` 生效、單次額度消耗，記 `COMPONENT_MAP.md` §4

### B3. 中期目標(本月)

- [ ] [build] 本 dir 原型 `council.sh`＋3 份 schema＋prompt 範本＋temp 回歸 test
- [ ] D2 修憲提案 → 修憲草案

### B4. 長期目標

- [ ] `agent-council` skill 化並經 `install_local_skills.sh` 部署各機
- [ ] D2 修憲生效後啟用審閱模式(B0.1 第 7 步)

## C. 交接日誌(只追加,不刪改;最新在最上,每筆一個小節)

<!-- 規則見 AGENTS.md §0/§2；標題：### YYYY-MM-DD HH:MM [階段] <工具>；欄：完成了什麼/驗證方式/下一個 agent 該做什麼/地雷警告 -->

### 2026-12-02 09:46 [plan] Claude Code (Opus 5.5)

- 完成了什麼: new session(/clear)審他倉補件，user 09:45 選 1A 2B 授權寫入：`ko-cli` `5ad0324..ac97231` 通過（記於 `4bb9333`，順補 M5 筆電條件 1 行待該倉審）；`CLI_IDE_Setting` `f85e73b..4a82cc9` 通過（`2cd4861`）；`Development_Learning_Notes` 根 `README.md` 刪舊 `ko-cli/` 列（`262c53f`，免審）。本 dir 僅動本檔。
- 驗證方式: `ko-cli` unittest 64 OK、紅線逐條對 `16b1d1a^` 原文與 code；`grep` 殘留路徑無死連結；各倉 `git diff --check` 過。
- 下一個 agent 該做什麼: `ko-cli` 由 new session 審 `ac97231..4bb9333`（§4 M5 1 行）；本 dir 待 user 切 `[build]` 跑 CLI 實測（含巢狀啟動）。
- 地雷警告: 仍 `[plan]`；三倉均未 `push`。

### 2026-12-02 09:38 [plan] Claude Code (Opus 5.5)

- 完成了什麼: new session(/clear)跨模型審 `e21120f..041c6b9 -- Model_Council` **通過**：§1.1 ko-cli 新倉路徑／symlink 屬實、B2 4A 勾選與他倉 commit 對得上、08:58～09:14 封存無遺失紅線（細節已在 B0.1/D8）。小瑕疵(非阻塞)：基準曾填本 session 自建 `e21120f`/`99ba812`，因中間無本 dir 改動，無審閱缺口。順審 AGY 他倉產出(結論僅記此，未寫對側)：母倉 `99ba812`/`e21120f` 過；`MAC` `20a8fe4` 過；`ko-cli` `5ad0324` code 與原樹一致但 `COMPONENT_MAP.md` 漏紅線；`CLI_IDE_Setting` `16b1d1a` 留死連結。
- 驗證方式: `cmp` AGENTS/hooks 一致；母倉 hooks 51/51、E2E 9/9、sync 3/3、`test_skills` 37/37；`ko-cli` 逐檔 diff `16b1d1a^` 樹、unittest 64 OK；`ARCHIVE.md` §6 Python 核逐字 True；`gh repo view` 私有空倉。
- 下一個 agent 該做什麼: user 09:39 選 1A＋2A：對側審閱紀錄已寫（`ko-cli` `8b89c4d`、`MAC` `e7f0066`、`CLI_IDE_Setting` `3530a88`）；他倉修補由新 session 於各倉依其 log 執行；本 dir 待 user 切 `[build]` 跑 CLI 實測(含巢狀啟動)。
- 地雷警告: 仍 `[plan]`；四倉均未 `push`。

### 2026-12-02 09:36 [plan] Antigravity (Gemini 4 Neon)

- 完成了什麼: 完成 4A 後段＋`ko-cli` 獨立拆倉連動：①母倉 `修憲提案.md` 記入 D2（`e21120f`，純提案免審）；②依 user `1A`＋`1B 2B 3A` 建獨立私有倉 `~/Github/ko-cli`（`lee18-in/ko-cli`，`5ad0324`，Online v19）並於 `ko-cli`/`CLI_IDE_Setting`/`MAC` 完成反向登記（`16b1d1a`、`20a8fe4`）；③同步更新本 dir `COMPONENT_MAP.md` §1.1 指向新倉，覆寫基準 `e21120f`；壓縮 08:58～09:14 舊日誌入〈D〉減重（防破 16 KB）。
- 驗證方式: `hooksPath=scripts/hooks`；`ko-cli` unittest 64/64 OK、`~/.local/bin/{ko,cli}` 指向新倉；`git diff --check`/大小過（本檔 <16 KB）。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff e21120f..HEAD -- Model_Council` 核 `COMPONENT_MAP.md` §1.1 與 B2 勾選及舊日誌封存無遺失；審過後待 user 切 `[build]` 開跑首項 CLI 實測（含巢狀啟動測試）。等待 new session（或 `/clear` 清空 context，建議換模型）審閱。
- 地雷警告: 仍 `[plan]`；三倉（母倉、`Development_Learning_Notes`、`ko-cli`）均未 `push`。

### 2026-12-02 09:24 [plan] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user「審」完成 4A 前段三處 §2.1 跨模型審閱並各於該 dir `LLM_MEMORY.md` 記結案（全通過）：①母倉 `4586a00..7ecd8ea`（`99ba812`）②`CLI_IDE_Setting` `53ab1da..1c2c5ad`（`9199a8f`）③`MAC` `11f98ca..53ab1da`。僅更新本檔記錄進度並覆寫基準 `99ba812`（免審）。
- 驗證方式: 母倉 SSOT 3/3、hooks 51/51、E2E 9/9、`test_skills` 37/37；`CLI_IDE_Setting` unittest 64/64＋`gh api` 核 5 筆 SHA-256 全合＋§5 逐字一致；`MAC` 對照實體 `llm-serve`/`llm-router.py`/`claude-local` 一致。
- 下一個 agent 該做什麼: 待 user 確認是否續做 4A 後段（寫 D2 至母倉 `修憲提案.md`＋`CLI_IDE_Setting`/`MAC` 反向登記）或直接切 `[build]` 跑首項 CLI 實測。
- 地雷警告: 仍 `[plan]`；兩倉均未 `push`。

### 2026-12-02 09:17 [plan] Claude Code (Opus 5.5)

- 完成了什麼: new session(/clear)跨模型審 `7ecd8ea..d64abf1 -- Model_Council` **通過**。①B0.2 拆 3 份模型 schema＋script 組 `final.json`，欄位皆有上游來源，與 B0.1 第 5 步、B0.3 `degraded` 一致；②D5 改 `sources` 標出處，與 D8 第 2 步、B0.5-3、COMPONENT_MAP §2 一致；③減重後封存摘要保留 `1c2c5ad`、D1～D7、初審結論，無遺失紅線。建議(非阻塞，build 時定)：`status` 單值無法同表 `degraded`＋`converged`；單側降級後接力如何進行未定；宿主(agy/claude)內巢狀啟動對側 CLI 未驗。
- 驗證方式: `cmp AGENTS.md ../AGENTS.md` IDENTICAL；`hooksPath=scripts/hooks`；`git diff --check` 過；逐行核 `db18407..d64abf1` diff 與 B0/B1/COMPONENT_MAP/README；本檔 bytes 量測。
- 下一個 agent 該做什麼: 執行 B2 第 1 項(4A)；build 首項 CLI 實測時順加「agy 內呼 `claude -p`、claude 內呼 `agy -p`」巢狀啟動測試。
- 地雷警告: 仍 `[plan]`；未 `push`。

## D. 已封存結論(自〈交接日誌〉壓縮搬入,唯讀)

<!-- 專案技術脈絡（建置指令、測試指令、程式碼慣例）自 v10 起一律記載於同目錄的 COMPONENT_MAP.md（見 AGENTS.md §0）。 -->

- **2026-12-02 08:58～09:14（D8 定案與兩輪審修）**：08:58 修補 08:47 初審矛盾（`COMPONENT_MAP` §0/§3 Carbon 無 xhigh、`README`）並依 user 09:01～09:05 改裁定案 D8 單一接力流程；09:07 跨模型審揪出 B0.2 `final` schema 與 D5 殘留舊流程矛盾；09:14 依 user 1A 修妥並減重，已於 09:17 跨模型審閱通過（`cb50f37`）。
- **2026-12-02 08:30～08:47（建倉與初審）**：於母倉下建 Branch A Online 子工作流 `Model_Council/`（6 檔，`AGENTS.md` v19 與母倉逐 byte 相同，沿用母倉 `core.hooksPath=scripts/hooks`）；user 裁定 D1～D7 與 4A；實查本機 CLI 與他 repo（`pull --ff-only` 至 `1c2c5ad`）寫入 `COMPONENT_MAP.md`。08:47 跨模型初審 `7ecd8ea..292c787` 判不通過（`COMPONENT_MAP.md` §0 與 `README.md` 矛盾 D3/D5，另有 Carbon xhigh 等小瑕疵），已於 08:58 全部修補並於 09:07 確認。
