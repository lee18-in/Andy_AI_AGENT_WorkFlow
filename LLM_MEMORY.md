# LLM_MEMORY.md — 工作記憶（本專案用）

## A. 目前狀態

- 目前階段: [maintain]
- 最後更新: 2026-07-05 / 當時階段: [maintain]
- 最新 commit: 60b49de [maintain] 新增 Playbook README
- 進行中任務: 重構專案結構，明確區分「開發專案」與「交付 playbook」
- 阻塞點: 無

## B. 專案架構（已定案）

### B1. 核心決策

| # | 決策 | 理由 | 狀態 |
|---|------|------|------|
| D1 | 外層本身是正常開發專案（用 AGENTS.md + LLM_MEMORY.md） | 清晰區分：專案本身的工作流 vs 交付的 playbook | 已定案 |
| D2 | 內層資料夾 `NewProject/` 與 `EXISTING_PROJECT_Playbook/` | playbook 範本與導入指南獨立存放 | 已定案 |
| D3 | 不用 PLAYBOOK_MEMORY.md，改用標準的 LLM_MEMORY.md | 對其他 AI 清晰，本質上就是正常專案 | 已定案 |

### B2. 文件結構

```
AI_AGENT_WorkFlow/  ← 正常開發專案
├── README.md       ← 說明外層是專案本身，內層是交付物
├── AGENTS.md       ← 本專案工作規則
├── CLAUDE.md       ← @./AGENTS.md
├── GEMINI.md       ← @./AGENTS.md
├── LLM_MEMORY.md   ← 本專案進度與記憶 ← 你在這
├── NewProject/     ← 【交付物1】新專案範本
│   ├── AGENTS.md
│   ├── CLAUDE.md
│   ├── GEMINI.md
│   ├── LLM_MEMORY.md
│   └── README.md
└── EXISTING_PROJECT_Playbook/  ← 【交付物2】現有專案導入指南
    └── AI_AGENT_WorkFlow_Playbook_EXISTING_PROJECT.md
```

## C. 短期目標（本週）

- [x] 重構 AGENTS.md（改為正常專案邏輯）
- [x] 建立 LLM_MEMORY.md（替代 PLAYBOOK_MEMORY.md）
- [ ] 更新 README.md（說明雙層結構）
- [ ] commit 本次架構調整

## D. 中期目標（本月）

- [ ] 測試「新專案導入」的完整流程（端對端）
- [ ] 測試「現有專案導入」的完整流程
- [ ] 蒐集首批導入案例的反饋
- [ ] 根據反饋迭代 playbook

## E. 長期目標

- [ ] 支援多 LLM 生態（Claude / Gemini / 開源等）的分化規則
- [ ] playbook 版本管理（相容性檢查）
- [ ] 累積典型專案導入套案（工程、資料科學、前端等）

## F. 交接日誌

### 2026-07-05 12:00 [maintain] 使用工具: Claude Code

- 完成了什麼:
  - 確認資料夾結構：NewProject/ + EXISTING_PROJECT_Playbook/
  - 改寫 AGENTS.md（改為正常專案邏輯，不再是 Playbook 規則）
  - 建立本記憶檔案，改用標準 LLM_MEMORY.md（不再是 PLAYBOOK_MEMORY）
- 下一個 agent 該做什麼:
  - 更新 README.md（說明本專案本身是開發專案，內層才是交付 playbook）
  - 刪除 PLAYBOOK_MEMORY.md
  - 驗證外層 GEMINI.md 是否應存在（如果 agent 不用 Gemini 就可移除或改用其他轉接）
  - commit 本次架構完善
- 地雷警告: 無

## G. 已封存結論（無）
