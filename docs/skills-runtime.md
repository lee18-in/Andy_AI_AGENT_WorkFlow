# Skills 實作與驗證

## 目前契約

- 來源決議：`COMPONENT_MAP.md` D42；九項裁定詳 `docs/skills-logic-audit-2026-11-27.md`。本檔描述落地行為；歷史審計保留。
- Installer：任何 prune／remove 前檢實體 target 與 `skills/` 來源是否相同或互為祖先；`--force` 不得略過。受管 symlink 刪連結本體；link／copy 均先在暫存備妥、完成後替換。symlink 無權限或 MSYS2 靜默深複製均改用受管副本；copy 失敗保留舊安裝，替換失敗嘗試還原，還原失敗保留 recovery path。
- 永久無 symlink 權限屬正式支援情境，不要求升權；複製安裝／更新／status／卸載須全過。原生 symlink 專屬 test 可因環境 SKIP，但不得以此跳過無權限 fallback 驗收，也不將 SKIP 當 PASS。使用者拉取來源後重跑 installer 更新副本。
- Scanner／upgrader：逐工作流目錄求最近 Git root，辨識巢狀獨立 repo／`.git` file；staging 按 repo 分開。同 repo 混合階段不猜 commit tag，回報需依管轄分批 stage／commit。
- 自動 Online 升級：D42 允許直覆已提交舊憲法；D45／v19 起僅當目標倉實際啟用 `core.hooksPath=scripts/hooks` 且具 v19 `pre-commit`（或同輪根層已排程／完成升級至 v19 標準 hook），且本次僅動 `AGENTS.md`／轉接頭時，**完全不碰 `LLM_MEMORY.md`**（不觸發 bloat/baseline/stage HOLD，dry-run／apply 判定一致，版本歷程由 `git log` 留存）。偵測到舊版標準 Playbook `pre-commit` 時於 repo 根自動升級至 v19 並記錄於 `LLM_MEMORY.md`（保留非標準自訂 hook）。異常大小、上古 §5 未搬遷仍 HOLD；相同／較新版正文漂移仍 HOLD。舊 `--force-overwrite-custom` 僅保留 CLI 相容，不略過異常防呆。
- Memory：解析完整多行阻塞欄；前筆待審全文縮排保留於阻塞點（空行與空阻塞欄不留尾端空白，禁插多餘空行），保原基準；無合法 hash 格式則 HOLD、不猜。保留任務、階段與 CRLF；新增 log 太大仍 HOLD、不截短待審。console 顯示 `PENDING_REVIEW`。
- 配套：補缺漏 CLAUDE／GEMINI 入口；repo 根補缺漏 hook、追加 hook LF rule。既有入口／hook／非空 hooksPath 不覆寫。用 `git rev-parse --git-path hooks` 找有效 default hooks；非 `.sample` file 存在則警告，不切換 hooksPath。
- 已最新版仍可跑 upgrader 修缺件。子工作流不寫 parent 配套；缺 repo 根 hook 回報需根層處理。缺 COMPONENT_MAP 只回報，不杜撰內容。aux 寫入遇 repo 內 symlink parent 則 HOLD（忽略 OS 上層 symlink 如 macOS `/var`），防越界。
- dry-run／前置 HOLD 不寫 file/config；檔案寫入失敗可能有部分變更，須依錯誤檢查，不能宣稱回滾。`UPGRADED` 代表升級動作完成，不等於配套全健康；須讀 WARN 與後續 audit。
- Playbook 副本：`src/` 維持單檔（全文貼給 agent 用）；`sync_skills.sh` 同步時把文末〈版本紀錄〉拆至 `references/playbook-{online,local}-changelog.md`，主檔該節只留指引（平時導入／稽核少讀 ~32 KB／~16 KB 歷史）；手動分支 C 版本比對才讀 changelog。`--check` 以同一拆法重算比對，主檔去指引＋changelog 可逐 byte 還原 `src/`。
- Council：執行檔 SSOT 在 `Model_Council/`（該 dir 23 test 用假 CLI），`sync_skills.sh` 單向複製；母倉 `test_skills.py` `AgentCouncilSkillTests` 4 項：SKILL.md 契約（不重抄 §2.1 判準）、零漂移、副本複製至 temp 以假 CLI 跑 `list`/`check`/`defaults`（驗 D4 拒 claude-* A 側、D9 缺參數 rc=2、無 `__pycache__`）、`--copy` 安裝含 3 支 skill。§2.1 審閱用途以目標倉憲法 `Council Review` 條為唯一判準。
- Git Sync：先三檔／hooks／dirty-tree 保存，後處理明示簽結；簽結只涵蓋 user 已閱項目。所有 push 分支共用驗證；既有測試須能對應目前 HEAD 內容與環境，否則重跑。D42 語意 merge 測過且獲 push 授權可帶待審推送；保基準與待審、推完停手，禁自審。

## 測試

```sh
python tests/test_skills.py -v
sh tests/run_hook_tests.sh
sh tests/run_e2e_playbook_tests.sh
sh scripts/sync_skills.sh --check
```

- Skills test 使用 temp Git repo 與假安裝目錄，不碰真實全域安裝或 remote；Python test 禁產生 repo 內 `__pycache__`。
- 覆蓋：重疊／force 保護、copy 失敗保舊／卸載／孤兒、symlink 重裝與 alias、LOCAL 外層＋Online 子 repo、各 repo hooks、dry-run、階段與補件、完整多行待審、異常基準、文案／舊 hash、既有 hook／config、缺 map、同版修復、dirty／bloat HOLD、CRLF、巢狀 staging、子目錄不越界。
- 2026-11-27 原 27 測項：Windows Python 3.13＋Git Bash 25 PASS、2 原生 symlink SKIP（WinError 1314）；Linux 上一手 `25cf060` 記錄 27/27 PASS、0 SKIP，已補齊原兩項。此 Linux 結果屬本輪 fallback 改動前版本。
- 無權限 test 固定模擬 `ln` 拒絕及回成功但深複製，驗預設安裝→更新→status→卸載；另驗 `ln` 與 `cp` 均失敗時保舊。不依賴測試機是否有 symlink 權限，兩條 fallback 都必跑。
- 2026-11-27 D43 Windows 驗收：29 tests，27 PASS、2 原生 symlink SKIP；永久無權限副本模式通過。
- 2026-11-27 Linux 驗收：29/29 PASS（0 SKIP，含 link 暫存替換成功分支與雙 fallback）；補下壓尾端空白修補、階段註解／粗體相容解析、動態版號與 v19 純憲法免改記憶／舊 hook 自動升級後擴充至 33/33 PASS（0 SKIP）。
- 2026-11-27 Windows 驗收：補 `core.hooksPath` 實檢與多層倉根 hook 升級 `dry-run`/`apply` 一致性後擴充至 35 tests（33 PASS、2 原生 symlink SKIP）。
- 2026-11-27 macOS 驗收：修 `pre-commit` `is_exempt_const_file()`（避 Bash 3.2.57 `$(...)` 內 `case` 語法錯）、`run_hook_tests.sh` `${_rc}`/`${_needle}`、`workflow_upgrade.py` 僅攔 repo 內 symlink parent（忽略 `/var`）與修補未含該 helper 之 v19 hook，及 `install_local_skills.sh` 絕對連結正規化；擴充至 `test_skills` 37/37 PASS（0 SKIP）、hooks 51/51（0 SKIP）、E2E 9/9、SSOT 3/3。
- Git Sync 為指令型 Skill，流程經靜態分支核對；既有 main 已實際 fetch／push，未實測 remote 分歧 merge。
