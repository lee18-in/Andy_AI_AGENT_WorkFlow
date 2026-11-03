# COMPONENT_MAP.md — 不衰減知識

## 六十秒進入狀況

本目錄是使用者個人化記憶庫，不是履歷網站或應用程式。

- 憲法：`AGENTS.md`（Playbook v10）
- 會衰減狀態：`LLM_MEMORY.md`
- 使用者記憶正本：`UPM.md`
- 管轄：只動本目錄。上層 `Andy_AI_AGENT_WorkFlow` 另有自己的記憶檔，禁止代寫。本目錄於 2026-10-28 自 `AndyLee18_Personal_Resume` 搬入。
- 目前沒有程式碼、測試或建置指令。交付物是結構化 Markdown。

## 檔案與契約

| 檔案 | 角色 | 誰寫 |
|---|---|---|
| `AGENTS.md` | 工作流憲法 | 使用者明示才能改 |
| `LLM_MEMORY.md` | 階段、下一步、交接事件 | 每個 session |
| `COMPONENT_MAP.md` | 本檔：結構、合併規則、否決理由 | 決策當下 |
| `UPM.md` | 使用者長期記憶正本 | 整理／新增記憶時 |

`UPM.md` 章節契約：

1. §1 指令 — 回答規則唯一正本，禁止再貼第二份
2. §2 身分
3. §3 職涯（現職／時間軸／能力／動向）
4. §4 專案（工作進行中／制度／已完成／個人／基礎設施／歷史）
5. §5 偏好（不重複 §1 操作細則）
6. §6 待確認 — 衝突與過時候選，禁止在此自行裁定

日期標記：`[YYYY-MM-DD]` 或 `[unknown]`。衝突用 `⚠️` 指向 §6。

## 2026-10-20 合併決策

來源：同一份 `UPM.md` 被多次匯入，形成五層重複（英文化摘要、繁中 §1–§5、英文 dated dump、空 stub、規則再貼兩次）。

否決：

- 不保留空 stub（「No career/project information stored」）— 與同檔完整職涯矛盾，屬匯入殘渣。
- 不把 §1 再抄進 §5 — 規則會膨脹；§5 只留偏好摘要。
- 不從上層履歷 repo 補事實 — 本檔只合併本檔已有內容，避免跨目錄靜默污染。
- 不把「較新」自動寫成「已發生」— 2026-10-20 時 M6／M5 購買、搬家入住、EAX200 第三版皆標未確認。2026-11-03 使用者只覆蓋前一項：M6／M5 已購入。秀水與 EAX200 仍適用本條。

採納：

- 英文名以 `[2024-07]`「Andy BR. Lee」覆蓋舊「Andy」；Andy 降為日常稱呼。
- 現職職稱以 `[2023-10-01]` Group Leader 為主條；「Hardware R&D engineer」降為職能描述並進 §6。此條被 2026-11-03 裁示覆蓋，見下節。保留本句是為了不抹掉當天怎麼合併的。
- 興趣並列不互斥：咖啡、車宿露營、中信兄弟 + NPB/MLB、模擬城市 + RO/Patapon 3。
- 居住：南屯為現居；秀水為預售搬遷，不合併成單一地址。
- 年資：履歷 13–14 年 vs 2006 起算約 20 年，以實際工作史為準（與上層履歷待辦一致，但本檔不改上層）。
- 規則正本取繁中最完整版，再併入 2026-10-20 獨有條款：硬體工程師語氣、禁用誇大俚語、Steelman first、禁止夾心回饋、行事曆 `AI雙子座`。
- Emoji：「適度」與「extensively」折衷為「非正式信件的掃描錨點，非熱情裝飾」。

## 2026-11-03 職稱與設備裁示

2026-10-20 把 Group Leader 當主條。2026-11-03 使用者改裁：對外職稱是 Hardware R&D。不是 Group Leader，也不是較長的「Hardware R&D engineer」。已購入 M6 Mac Mini 32GB、M5 MacBook Air 16GB。秀水是否入住、EAX200 第三版仍未裁定。§5.3「Altium 不走 Mac mini VM」講的是 Altium 作業方式，不因買了 M6 而刪。年資仍以實際工作史為準。

## 環境隱性條件

- 本目錄在上層 git repo 內，目前整夾 `?? UserPersonalizedMemory/` 未追蹤。
- 上層 HEAD（接手時）：`d4a3ae2 [maintain] 升級 AI agent 工作流至 Playbook v10`。
- 上層有自己的 `LLM_MEMORY.md`，階段為 build／待審閱堆疊；與本目錄無關。
- 本目錄沒有自己的 `scripts/hooks/`；沿用上層 `scripts/hooks/`。
- 上層 pre-commit 依「最近工作流根目錄」判定：目錄同時有 `AGENTS.md` + `LLM_MEMORY.md` 才算。本目錄兩檔成對時，只要求本目錄 `LLM_MEMORY.md` 入本次 commit，**不要求**上層那份。先前「納入上層會卡死」已否決。
- 本目錄 agent 仍禁止改上層 `AGENTS.md` / `LLM_MEMORY.md` / `COMPONENT_MAP.md`。
- Shell 是 Windows PowerShell：不要用 `&&` 串命令，用 `;`。
- 編碼：UTF-8 + 繁體中文。

## 驗證台帳

| 日期 | 驗證什麼 | 方法 | 結果 |
|---|---|---|---|
| 2026-10-20 | 原 `UPM.md` 重複結構 | 通讀 325 行 | 規則區塊出現 ≥3 次；職涯／專案有完整稿與空 stub 並存 |
| 2026-10-20 | 本目錄工作流檔 | `Glob` | 無 `LLM_MEMORY.md`／`COMPONENT_MAP.md`，本次新建 |
| 2026-10-20 | git 範圍 | `git log -1`、`git status --short` | HEAD `d4a3ae2`；`UserPersonalizedMemory/` 未追蹤 |
| 2026-10-20 | 合併後 `UPM.md` | 人工對照原五層來源 | 獨有事實均入對應章；衝突入 §6；規則只留 §1 |
| 2026-11-03 | §6 能否從五層原稿找回 | 履歷倉庫 `494f53a` 是 `UPM.md` 第一次入庫；父提交 `d4a3ae2` 無此檔；工作區搜尋沒有空 stub 原文 | 325 行原稿不在版控。§6 只列檔內已點名的未裁定項，不臆造其餘八項 |
| 2026-11-03 | 職稱與電腦 | 使用者 10:16 原話 | 對外 Hardware R&D；M6 Mac Mini 32GB 與 M5 MacBook Air 16GB 已購入。秀水、EAX200 未答 |
