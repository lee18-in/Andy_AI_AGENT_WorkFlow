# Skills 實作與驗證

## 目前契約

- 來源決議：`COMPONENT_MAP.md` D42；九項裁定詳 `docs/skills-logic-audit-2026-11-27.md`。本檔描述落地行為；歷史審計保留。
- Installer：任何 prune／remove 前檢實體 target 與 `skills/` 來源是否相同或互為祖先；`--force` 不得略過。受管 symlink 刪連結本體；`--copy` 先建暫存副本、完成後替換，copy 失敗保留舊安裝；替換失敗嘗試還原，還原失敗保留 recovery path。
- Scanner／upgrader：逐工作流目錄求最近 Git root，辨識巢狀獨立 repo／`.git` file；staging 按 repo 分開。同 repo 混合階段不猜 commit tag，回報需依管轄分批 stage／commit。
- 自動 Online 升級：D42 允許直覆已提交舊憲法，記錄原 Git hash，不再宣稱「無模板外自訂規則」。異常大小、上古 §5 未搬遷仍 HOLD；相同／較新版正文漂移仍 HOLD。舊 `--force-overwrite-custom` 僅保留 CLI 相容，不略過異常防呆。
- Memory：解析完整多行阻塞欄；前筆待審全文縮排保留於阻塞點，保原基準；無合法 hash 格式則 HOLD、不猜。保留任務、階段與 CRLF；新增 log 太大仍 HOLD、不截短待審。console 顯示 `PENDING_REVIEW`。
- 配套：補缺漏 CLAUDE／GEMINI 入口；repo 根補缺漏 hook、追加 hook LF rule。既有入口／hook／非空 hooksPath 不覆寫。用 `git rev-parse --git-path hooks` 找有效 default hooks；非 `.sample` file 存在則警告，不切換 hooksPath。
- 已最新版仍可跑 upgrader 修缺件。子工作流不寫 parent 配套；缺 repo 根 hook 回報需根層處理。缺 COMPONENT_MAP 只回報，不杜撰內容。aux 寫入遇 symlink parent 則 HOLD，防越界。
- dry-run／前置 HOLD 不寫 file/config；檔案寫入失敗可能有部分變更，須依錯誤檢查，不能宣稱回滾。`UPGRADED` 代表升級動作完成，不等於配套全健康；須讀 WARN 與後續 audit。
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
- 2026-11-27 Windows Python 3.13＋Git Bash：27 tests，25 PASS、2 SKIP；symlink 建立遭 WinError 1314，兩項須到有權限 Windows 或 Unix 重驗。Git Sync 為指令型 Skill，流程經靜態分支核對，未實際 fetch／merge／push。
