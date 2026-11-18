> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

# AGENTS 下次要改的清單

收集下次要動 `AGENTS.md` 與 `src\AI_AGENT_Playbook_Online.md`、`src\AI_AGENT_Playbook_LOCAL.md` 的項目。這裡只記想法，不改憲法，也不改 `src/` 裡兩份 Playbook。

真的要改時，另開一次，對著這份清單改。改完的條目從這裡刪掉，或標成已做。

每一條寫三件事：**哪一節、改成什麼、為什麼。**

寫法：`- §2｜交接基準 commit 改成必填雜湊｜空值時下一手無法 diff`

`憲法候選議題-宣告未驗證.md` 是已結案的事證，不是這份清單；2026-10-28 的九條已於 Online v12／LOCAL v6 落地並清空。新點子寫在下面。

## 要修正

- `B-Step 1`（Online／LOCAL 同步）｜掃描回報清單補列 `COMPONENT_MAP.md` 的存在狀況與大小｜目前 Online L96 僅列 `AGENTS`／`CLAUDE`／`GEMINI`／`LLM_MEMORY`／`README`，漏掉必建三層之一的 `COMPONENT_MAP.md`
- 釐清 D 區既有 TODO「`B-Step 2` 掃描對照表」與「`Micro-Loop`」、E 區「多 LLM 分化」邊界｜(1) 專案設定檔掃描屬 `B-Step 4` 非 `B-Step 2`，且 `Playbook_Online.md` 已 63.7 KB 不宜再塞大型技術棧對照表；(2) `Micro-Loop` 不強制寫入通用憲法本體（免干擾佔多數的純筆記倉並暴增 Token）；(3) 多 LLM／硬體窗口差異放外層轉接頭或本機啟動腳本，不進各倉一致的 `AGENTS.md`｜對齊 D13 憲法純化、省必讀 Token 並防雲端限流與本地 32GB 爆窗（詳 `COMPONENT_MAP.md` §2 備忘）

## 要新增

- §2（Online 版）｜新增「同步 Git 任務衝突處理」規範，並補四項防呆：(1) 優先用 Git `:1:`/`:2:`/`:3:` 索引檢視，若須另存雙方版本一律放 `/tmp/` 且合完刪除（禁留工作樹觸發 `[takeover]` 誤提交或外洩）；(2) 明定 `LLM_MEMORY.md`（保交接降序與待審下壓）／`COMPONENT_MAP.md` 衝突合併法則；(3) 區分 `pull --rebase`（改寫未推 hash 觸發 §2 hash 失效警報）與 `merge`（解衝突提交仍受 `pre-commit` 檢查）；(4) 訂「大量衝突」量化門檻，遇業務邏輯二選一或 `AGENTS.md` 衝突禁 AI 擅自語意合併，須停手請使用者裁決｜避免機械覆蓋或暫存檔／記憶序錯亂造成語意與版控毀損
- §0〈防膨脹維護〉（Online／LOCAL 雙版同步）｜新增 `COMPONENT_MAP.md` 定期精煉與容量上限（建議門檻 `16～20 KB`）並補三項防呆：(1) **有效**長篇明細／實測台帳拆入按需子檔（如 `docs/`），**不得混入專存失效歷史的 `ARCHIVE.md`**；(2) 主檔須保留高密度核心紅線與契約摘要並附精確一句指路（禁為了湊字數刪成模糊字句，或拆太碎害日常任務多花多輪工具翻找反耗更多 Token）；(3) 同步評估 §2.1 免審白名單是否納入指定分流路徑（或維持人工審閱設計），避免純防膨脹整理觸發待審塞車｜目前 §0 僅寫「永不封存」且無上限（實測 `buswatch` 已達 `74.3 KB / 29.2K tok`），同步減少雲端冷啟動 Token 消耗／TPM 限流與本地 32GB 爆窗風險；另否決「新增第 4 份文件紀錄專案上下文」方案（詳 `COMPONENT_MAP.md`）

## 要刪除

-
