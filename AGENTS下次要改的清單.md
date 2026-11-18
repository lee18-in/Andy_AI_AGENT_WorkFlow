> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

# AGENTS 下次要改的清單

收集下次要動 `AGENTS.md` 與 `src\AI_AGENT_Playbook_Online.md`、`src\AI_AGENT_Playbook_LOCAL.md` 的項目。這裡只記想法，不改憲法，也不改 `src/` 裡兩份 Playbook。

真的要改時，另開一次，對著這份清單改。改完的條目從這裡刪掉，或標成已做。

每一條寫三件事：**哪一節、改成什麼、為什麼。**

寫法：`- §2｜交接基準 commit 改成必填雜湊｜空值時下一手無法 diff`

`憲法候選議題-宣告未驗證.md` 是已結案的事證，不是這份清單；2026-10-28 的九條已於 Online v12／LOCAL v6 落地並清空。新點子寫在下面。

## 要修正

-

## 要新增

- §2（Online 版）｜新增「同步 Git 任務衝突處理」規範：同步遠端時自動處理衝突；若遇大量衝突，先將雙方／衝突版本完整保留另存，待 LLM 讀過上下文後再進行語意合併｜避免機械覆蓋或直接解決大量衝突造成內容遺失或語意錯亂
- §0〈防膨脹維護〉（Online／LOCAL 雙版同步）｜新增 `COMPONENT_MAP.md` 容量上限（建議 12～16 KB）與定期壓縮分流機制：超標時保留〈六十秒進入狀況〉、架構／環境與契約總表，過長之實證細節與歷史台帳拆入按需查閱子檔（如 `docs/` 或 `ARCHIVE.md`，不在強制第一步讀取清單）｜目前僅規範日誌 10 KB 上限，未限制永不封存之 `COMPONENT_MAP.md`（部分專案已膨脹至 74 KB / 29K tokens），易加劇雲端模型 Token 消耗／提前限流並撐爆本地上下文窗口

## 要刪除

-
