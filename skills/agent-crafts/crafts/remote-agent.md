> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

# 職人層：遠端代理驅動本機 CLI

| 編號 | 情境 | 做法 | 為什麼 | 驗證方式＋日期 | 適用環境版本 | 來源倉 |
|-|-|-|-|-|-|-|
| CR-AGENT-001 | 多倉／多日長流程 | 本機開 LLM CLI（Claude Code）→ 開 Remote Control → 遠端代理（Duet）只下指令、執行在本機；每倉獨立 session、禁 push、test 失敗／衝突／修憲停手回報、禁自審（留 user 簽結或會審）；權限模式沿用本機 session | 執行在本機 → hook／`core.hooksPath` 照常生效；勿用代理雲端 VM 直接改倉（無本機 hook 與 skill） | user 指定＋2026-12-17 | Claude Code＋Remote Control | Andy_AI_AGENT_WorkFlow |
