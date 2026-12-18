> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

# 結構與跨模組契約（`COMPONENT_MAP.md`〈專案環境〉分流子檔）

> 觸發：新增／搬移／改名 script、skill、模板或頂層檔，或找檔案位置前讀；佈局變動同步更新本檔。

```
Andy_AI_AGENT_WorkFlow/          ← 獨立 repo（自 Development_Learning_Notes 拆出）
├── .gitattributes               ← 鎖定全部 shell/Python script text eol=lf（防 Linux dash CRLF 死鎖）
├── LICENSE                      ← MIT 授權全文（D48）
├── config/models.json           ← 模型代號／等級／強度單一真相源（D49；會審與 ko-cli 讀取）
├── scripts/hooks/pre-commit     ← 模板 6 原文：往上找成對 AGENTS.md+LLM_MEMORY.md 判管轄＋D52 檢1/3/4/5(perl)
├── scripts/hooks/commit-msg     ← 模板 6 原文：驗 [plan|build|maintain|takeover] 與白名單＋D52 檢2 鎖定區
│                                   （兩 hook 第 3 行 `# hook-rev: N`＝模板 6 修訂號，獨立於 Playbook-Version；`workflow_upgrade.py` 依標準簽名＋rev 落後自動覆寫，改 hook 必 +1）
├── scripts/check_hooks.sh       ← 跨倉／單倉 core.hooksPath 健檢工具（預設唯讀，--fix 僅修空值倉；不進模板 6）
├── scripts/sync_skills.sh       ← 逐 byte 同步 Playbook／CHANGELOG→`references/`、`src/templates/`→`skills/agent-workflow/templates/`、hooks→`templates/online/hooks/`、check_hooks.sh、Model_Council/；--check 驗零漂移＋孤兒＋根 `AGENTS.md`==模板（落後版號標 PENDING）
├── scripts/run_tests.py         ← 統一精簡測試 runner（5 套全過 6 行、失敗只印錯處、Win 無 sh 標 SKIP 回 4；D50 P3）
├── scripts/install_local_skills.sh ← 安裝 skills/* 至本機全域目錄（先暫存試建 symlink，無權限自動受管副本，防重疊誤刪＋孤兒清理）
├── skills/{agent-workflow, agent-git-sync, agent-council, agent-crafts}/ ← 標準 Agent Skills（[套WF] 含 _workflow_lib/scan/upgrade/handover/check；[全同步]；[會審]；職人層）
├── crafts/*.md                  ← 職人層 SSOT（跨倉 know-how；`sync_skills.sh` 同步入 `agent-crafts`）
├── docs/{skills-logic-audit-2026-11-27.md, skills-runtime.md, env-pitfalls.md} ← Skills 審計、落地契約、環境地雷明細
├── AGENTS.md                    ← 規則層（本倉 Online v22）
├── CLAUDE.md / GEMINI.md        ← @./AGENTS.md
├── LLM_MEMORY.md / COMPONENT_MAP.md / ARCHIVE.md
├── 修憲提案.md                  ← 常駐未拍板提案收集籃（定稿草案改用一次性修憲草案.md，升版同次 git rm）
├── LLM_Skills/PLAYBOOK.md       ← 外部 LLM tool/skill/memory 參考
├── 憲法候選議題-宣告未驗證.md   ← 2026-09-12 全機稽核事證（D29～D33）
├── src/{AI_AGENT_Playbook_*.md, CHANGELOG_*.md, templates/{online,local}/*.md.tmpl}
└── tests/{run_hook_tests.sh, run_e2e_playbook_tests.sh, test_skills.py}（v22 遷移邏輯 `skills/agent-workflow/scripts/_l1_migrate.py`）
```
