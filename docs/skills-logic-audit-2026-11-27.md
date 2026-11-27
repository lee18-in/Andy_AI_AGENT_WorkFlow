# Skills 邏輯審計 — 2026-11-27

- 基準：`714894c`；範圍：本倉 2 份 `SKILL.md`、bundled scripts／references、安裝／同步 scripts、相關 test。
- 結論：不通過；5 項 P1、4 項 P2。以下「修法」為建議，未實作、未視為 user 定案。
- **後續狀態（2026-11-27 13:36）**：user 已逐條拍板 9 項修補方案並**全數採納 Codex `fc6a4c6` 複審提出之 3 項補強**（見文末〈User 裁定與意見標註〉及 `COMPONENT_MAP.md` D42），交回 Codex 再審一次後開修。
- 本次僅新增審計紀錄；未改 `skills/`、`scripts/`、`src/` 或 `AGENTS.md`；未操作實際 remote／全域 Skills 安裝。
- P1：可能破壞來源、遺失規則摘要／review 範圍，或繞過強制 review。P2：流程誤判、驗證缺口、狀態紀錄錯誤。

## 1. P1 — 安裝目的地與來源重疊會先刪來源

- 位置：`scripts/install_local_skills.sh:114`、`:196`、`:220`。
- 條件：`--copy --force --target <本倉>/skills`；或解析 symlink 後目的地與來源重疊。
- 原因：未 canonicalize／檢查來源與目的範圍；copy 分支先 `rm -rf "$dest"`，再 `cp -R "$skill_dir" "$dest"`。同一路徑時來源已刪。
- 沙盒實測：複製 installer 至 temp 假 repo，建立 `skills/demo/SKILL.md`，以自身 `skills/` 為 target；exit `1`、`source_exists=false`、`cp: cannot stat .../skills/demo`。正式 repo 無異動。
- 修法：任何 prune／remove 前，驗證解析後來源與目的不相同、不互為祖先；`--force` 不得略過此檢查。先完成暫存複製再替換既有安裝。

## 2. P1 — 自訂規則偵測僅看標題／大小，覆蓋後卻宣稱不存在

- 位置：`skills/agent-workflow/scripts/workflow_upgrade.py:161`、`:291`、`:396`。
- 條件：v16 標準憲法原段落增加 bullet，仍維持原 `##` 標題與 4,000～18,000 B 大小。
- 原因：`detect_custom_agents()` 未比較已知版本正文；不屬額外 `##` 標題的增刪改均可漏過。`--force-overwrite-custom` 同樣生成固定「無模板外自訂規則」文字。
- 沙盒實測：取 repo 歷史 v16 模板，追加 `部署必須保留 audit.json；不得自動刪除。` 並 commit；不加 force 執行，結果 `UPGRADED`，新憲法無該規則，log 卻含「無模板外自訂規則」，亦無舊規則摘要。原內容仍可由 Git hash 找回，並非 Git 歷史永久遺失。
- 違反：Online Branch B-Step 2／C-Step 3 要求覆蓋前辨識、摘錄模板外規則。
- 修法：以已知舊版本模板比對；無可靠基準則 HOLD，人工確認差異及摘要後才覆蓋；禁止固定宣稱無自訂規則。

## 3. P1 — 接手 review gate 未落實，待審只下壓就繼續升級

- 位置：`skills/agent-workflow/SKILL.md:45`、`scripts/workflow_upgrade.py:334`（相對同 Skill）；`skills/agent-git-sync/SKILL.md:20`、`:27`。
- 條件：目標首筆 log／阻塞點仍有待審；或一般 `推` 觸發，沒有 user 簽結語句。
- 原因：upgrader 偵測待審後僅保留基準與下壓，仍走寫入。Workflow 的 preferred path 直接 dry-run → apply；Git Sync 僅在條件式 Step 0 讀三檔，普通路徑未列先審 pending 的步驟。Step 0 又早於 dirty-tree 檢查，無法保證所稱「pure LLM_MEMORY commit」。
- 沙盒實測：首筆 `本次改動需要審閱：前筆 code`，仍回 `UPGRADED`、`base=keep:...`、`push_down=yes`；不存在 review 結論輸入／阻擋條件。
- 違反：`AGENTS.md` §0／§2.1 明訂先保存 dirty tree、審閱待審、再覆蓋基準與開工；下壓不是審結。
- 修法：兩 Skill 共用明確接手順序；upgrader 遇未結 review 應 HOLD，簽結／獨立審結紀錄成立後再套用；Git Sync 將三檔／dirty／review 檢查移至任何 commit 或 merge 之前。

## 4. P1 — 多行阻塞點漏判，交接基準被往前移

- 位置：`skills/agent-workflow/scripts/workflow_upgrade.py:307`、`:334`、`:357`。
- 條件：首筆 log 無待審；阻塞點首行為一般阻塞，後續縮排列點才寫待審。例如：

```text
- 阻塞點: 環境問題待處理
  1. 需要審閱：未結 code；基準 deadbee..HEAD
```

- 原因：`m_blk` 只抓單行值，`blk_rev` 不掃完整阻塞區塊。首行空白時 `\s*` 偶可吞到下一行，但仍不能涵蓋完整清單。
- 沙盒實測：上述排列回 `DRY-RUN`、`base=set:<目前 HEAD>`、`push_down=no`；相同 fixture 待審放首行時為 `base=keep:<舊基準>`。apply 使用同一份已計算的新 memory，會縮短後續 `git diff` review 範圍。
- 修法：以欄位／section 邊界解析完整阻塞內容；任何未結項目保留原基準；加入多行、多項目、已結／未結混合 case。

## 5. P1 — 語意 merge 新改動剛標待審，下一步卻直接 push

- 位置：`skills/agent-git-sync/SKILL.md:63`、`:68`、`:73`；對照 `skills/agent-workflow/SKILL.md:72`。
- 條件：同步分歧分支，agent 本輪語意解決 code／config 衝突並 commit。
- 原因：Step 3 正確要求 `本次改動需要審閱`，Step 4 只要求 user 授權 push 與 tests 通過，未停止剛產生的待審。Workflow Skill 明文要求相同情況 commit 後停手，兩 Skill 相反。
- 靜態驗證：沿 Step 3.3 → 3.4 → Step 4，無 new-session／事後簽結／事前豁免判斷。未實際推 remote。
- 違反：`AGENTS.md` §2.1「halt after commit」。既有改動的「我看過 推」不能自動視為豁免稍後產生的 merge resolution。
- 修法：新產生非免審改動時 commit 後停手；只有明示事前豁免或完成後續簽結才能續推。Policy 1B 與憲法關係須明確，不能把 push 授權等同 review 豁免。

## 6. P2 — Ahead-only 路徑跳過 mandatory test gate

- 位置：`skills/agent-git-sync/SKILL.md:44`、`:64`。
- 條件：`git rev-list` 得 `A 0`。
- 原因：直接跳 Step 4，但 build/test 命令僅在 Step 3.4 定義；Step 4 的「all checks/tests passing」沒有在此分支取得證據。
- 靜態驗證：`Step 2 A 0 → Step 4` 不經 Step 3.4。未實際推 remote。
- 影響：若沒有目前 HEAD 的有效驗證紀錄，仍可能按步驟直接推送，與 Skill「verified auto-push」承諾矛盾。
- 修法：把驗證獨立為所有 push 共用 gate；已有可對應目前 HEAD 的有效結果可引用，否則依 `COMPONENT_MAP.md` 跑必要 checks。

## 7. P2 — 遞迴掃描共用外層 git_root，巢狀獨立 repo 誤判

- 位置：`skills/agent-workflow/scripts/workflow_scan.py:148`、`:165`；`workflow_upgrade.py:554`。
- 條件：LOCAL 工作流包含獨立 Git 子 repo，或 Git repo 內另有獨立 Git repo／submodule。
- 原因：每個外層 root 只算一次 `git_root`，後續所有 `wf_dir` 沿用。沒有逐目錄偵測最近 Git 邊界。
- 沙盒實測：LOCAL 外層 + Online v16 子 repo，scan 子 repo 為 `MISMATCH online!=local`；Online 外層 + Online 子 repo，從外層升級子 repo 得 `HOLD:DIRTY_AGENTS`，直接對同一乾淨子 repo 則 `UPGRADED`。
- 影響：模式、hooks、Git history 與 staging 歸屬錯誤，批次結果依入口不同。
- 修法：逐 workflow 求最近 Git root，依真實 repo 分組；對獨立 repo／submodule 明確切換遍歷與 stage 邊界。

## 8. P2 — 階段紀錄與 commit 一律寫 maintain

- 位置：`skills/agent-workflow/scripts/workflow_upgrade.py:350`、`:395`、`:595`。
- 條件：目標 `目前階段: build` 或 `plan`。
- 原因：未讀取目前階段，更新時間、log 標題及建議 commit 固定 `[maintain]`；目前階段本身仍保留原值。
- 沙盒實測：同檔同時為 `目前階段: build`、`最後更新: ... / 當時階段: maintain`。
- 影響：交接紀錄自相矛盾；按印出命令 commit 也不符合目前階段。Branch C 回報範例同樣固定 maintain，與憲法階段約束未對齊。
- 修法：沿用已宣告階段；若該階段不允許目標動作，HOLD 並由 user 裁定，不得由 script 假定切階段。

## 9. P2 — 升級成功只代表兩檔改寫，未驗完整工作流

- 位置：`skills/agent-workflow/scripts/workflow_upgrade.py:197`、`:455`；`skills/agent-workflow/SKILL.md:50`、`:57`；`README.md:69`。
- 條件：舊版專案缺 `COMPONENT_MAP.md`、hooks／attributes 或其他必要配套。
- 原因：auxiliary check 只在 map 存在時驗大小；apply 只寫 `AGENTS.md`／`LLM_MEMORY.md`，成功路徑未接完整 AUDIT／缺件處理。README 卻描述確定性升級多份實體檔與 hooks。
- 沙盒實測：移除 fixture 的 map，且未裝 hooks；仍 `UPGRADED`，兩者保持不存在。`check_hooks.sh` 對缺雙 hook 的 repo 回 `[NO_HOOKS]`，exit 卻為 `0`；單看退出碼不能證明健康。
- 修法：區分「憲法兩檔升版成功」與「工作流完整驗收」；完成後檢查／回報 map、adapters、hooks、attributes 等缺件，依 Branch C 選定範圍處理，未完成不得總結全套健康。不可為補件覆寫既有 custom hooksPath。

## 驗證紀錄與限制

| 方法 | 結果 |
|---|---|
| `sh scripts/sync_skills.sh --check` | 3/3 一致；排除 bundled references／check_hooks 漂移 |
| `sh scripts/check_hooks.sh <本倉>` | 1/1 OK |
| `python skills/agent-workflow/scripts/workflow_scan.py <本倉>` | v17／AUDIT／hooks OK／clean |
| `sh tests/run_hook_tests.sh` | 42 PASS、0 FAIL；ksh 未安裝跳過 |
| `sh tests/run_e2e_playbook_tests.sh` | 9 PASS、0 FAIL |
| temp Git fixtures + Python module calls／Git Bash installer | 重現上列 custom／pending／多行／巢狀／階段／缺件／來源重疊 |
| 2 份 SKILL 分支逐步追蹤 | 確認同步 review／test gate 矛盾；未實際 fetch／merge／push |

- 既有 test 主要覆蓋模板 hooks 與 Playbook A/B/C 模擬；未呼叫 Skills 的 scan／upgrade／install 實作。故 42/42、9/9 全綠不能排除本次缺陷。
- temp fixtures 使用歷史 v16 模板（`28ac620^`），搭配最小有效 memory；upgrader 以直接呼叫 `process_dir()` 驗證寫入／HOLD 分支，巢狀 case 比較外層與最近 Git root。
- Sandbox 清理遇 Windows Git objects read-only；已確認 temp 絕對路徑後，PowerShell `Remove-Item -LiteralPath -Recurse -Force` 仍被自動核准檢查拒絕（僅回傳 `blocked by policy`）。保留 `%TEMP%/skill-audit-14i3cj7v`、`%TEMP%/skill-audit-kyul2iof` 與 `skill_logic_audit_20261127.py`／`skill_logic_audit_extra_20261127.py`／`skill_logic_audit_20261127.out`；均為本輪 fixture／驗證檔，未在 repo 留測試殘檔。
- 所有修法待 user 裁定；未以本次審計重寫既有已定案架構。

---

## User 裁定與意見標註（2026-11-27 13:28；13:36 納入 Codex `fc6a4c6` 三點補強）

> 本節為 user 逐條審閱上述 9 項缺陷後的正式裁定，並全數採納 Codex `fc6a4c6` 複審指出之 3 項契約／實作補強；交回 Codex 再審一次（連同 `COMPONENT_MAP.md` D42），通過即開修 Skills 程式碼。

| 項目 | 裁定方向 | User 意見與修補定案（含 Codex 三點補強） |
|---|---|---|
| `#1` (P1) 來源重疊誤刪 | **採納修補（補強 symlink 區分）** | `install_local_skills.sh` 任何 `rm`/prune 前，**僅對目標上層目錄（`target_root`）做真實路徑解析（canonicalize）**，驗證其與來源目錄不重疊、不互為祖先（`--force` 禁略過）；**不追蹤既有 `dest` symlink 本體**，對合法受管 symlink 僅執行 `unlink`（`rm -f`）避免誤擋正常重裝／解除安裝；`--copy` 先複製暫存再替換。 |
| `#2` (P1) 自訂規則漏判與文案 | **D42 例外：直接升版＋改實話文案** | **User 意見**：`AGENTS.md` 已全英文且依 D12/D13 禁各倉手改，實務上不會手改，無須維護歷代 hash 白名單卡批次升版。**定案（明訂為 Branch C 自動摘錄之 user 核准例外，入 D42；手動執行 Playbook Branch B/C 仍守原規範）**：自動腳本一律整份覆蓋最新版（僅留異常大小／上古 §5 未搬家防呆），刪除不實「無模板外自訂規則」，改實話記「依 D42 整份覆蓋為最新版（舊版留存於 Git hash `<hash>`）」。 |
| `#3` (P1) 待審與 review gate | **D42 例外：保留升級＋修順序 bug** | **User 意見**：`[套WF]` 僅升骨架不動 code，守住「不動原交接基準＋完整下壓待審＋顯眼提醒」即可由下輪批次審閱，不另加 HOLD 卡批次升級。**定案（明訂為 §0／§2.1 一般開工字面之 user 核准例外，入 D42，限 `[套WF]` 純骨架升版）**：維持允許帶待審升級；**必修 bug**：`agent-git-sync` 將 `git status` 未提交變更檢查移至 Step 0 簽結之前。 |
| `#4` (P1) 多行阻塞點漏判 | **採納修補** | `workflow_upgrade.py` 依欄位／章節邊界完整解析整個 `阻塞點` 區塊再判待審與附加下壓，杜絕基準前移。 |
| `#5` (P1) 語意 merge 後直推 | **D42 例外：帶待審可直推** | **User 意見**：跨 OS 實機測試（如 Linux 改完推去 Windows 測）必須先 `push` 才能換系統驗證；`push` 是遠端同步≠審閱結案。**定案（明訂為 §2.1 停手字面之 user 核准例外，入 D42，限語意 merge 完成且測過並具 user `推`／`[全同步]` 授權）**：可帶待審直推，必保留 `本次改動需要審閱` 與原交接基準、推完即停手並醒目回報尚有待審（仍嚴禁自審）。未解紅線衝突（`AGENTS.md`／`目前階段`／業務二選一）或測試失敗仍停手問 user，不靜默直推。 |
| `#6` (P2) Ahead-only 跳過測試 | **採 2A** | 將 Verification Gate 抽至 Step 4 前共用；允許引用 `LLM_MEMORY.md` 對應目前 `HEAD` 的既有測試通過紀錄（免剛測完又重跑），無對應紀錄才跑測試。 |
| `#7` (P2) 巢狀獨立 repo 誤判 | **採納修補** | `workflow_scan.py`／`workflow_upgrade.py` 改逐工作流目錄各自求最近 `git_root`，並分 repo 輸出 staging 指令。 |
| `#8` (P2) 固定寫 `maintain` | **採 3A** | 沿用目標 `LLM_MEMORY.md` 既有 `目前階段` 於 `最後更新`、日誌標題 `[<stage>]` 與建議 commit 標籤（同步補註 Playbook `C-Step 4` 範例）。 |
| `#9` (P2) 升級缺件與 README 落差 | **採 4B（補強保護 `.git/hooks`）** | `workflow_upgrade.py --apply` 自動順手補建缺漏之 `CLAUDE.md`、`GEMINI.md`、`.gitattributes`、`scripts/hooks/*`；**啟用 `core.hooksPath=scripts/hooks` 前，除不覆寫非空值外，必先掃描 `.git/hooks/` 是否已有非 `.sample` 既有 hook 腳本——有則保留不動並印警告（守 Branch B-Step 6）**；並於摘要回報 `COMPONENT_MAP.md` 缺件，對齊 `README.md`。 |
| 驗證補洞 | **採納新增** | 補建 Skills 專屬自動測試（覆蓋 `install_local_skills`、`workflow_scan`、`workflow_upgrade`，含受管 symlink 重裝／卸載、`.git/hooks` 衝突保護、多行阻塞點、巢狀 repo 等 case），補足 42/42 與 9/9 盲區。 |

### 回應 Codex 複審三點（`fc6a4c6`，2026-11-27 13:36）

1. **D42 與 `#2` 例外定位**：已改以明確「user 核准之 Skills 實務例外（不改憲法全文）」寫入 `COMPONENT_MAP.md` D42 與上表 `#2`/`#3`/`#5`，不再宣稱與現行條文字面零差異，同時保留手動執行 Playbook 與禁自審／紅線硬停原則。
2. **`#9` 既有 `.git/hooks/` 保護**：已納入上表 `#9` 硬條件——`core.hooksPath` 為空時若 `.git/hooks/` 含任何非 `.sample` 檔案，絕不自動啟用 `scripts/hooks`，改印警告交 user 裁決。
3. **`#1` 合法受管 symlink 區分**：已納入上表 `#1` 硬條件——僅對 `target_root`（及非 symlink 實體路徑）做 canonicalize 重疊檢查；既有受管 symlink 走安全 `unlink`（`rm -f`），避免順鏈追回來源而誤擋正常重裝／解除安裝。
