# ARCHIVE.md — Model_Council 封存區(唯讀，按需查)

## 0. 索引總表

日期｜#標籤｜錨點｜摘要
2026-12-10｜#D11-D14 #B1-B4 #會審 #結案｜§25｜15:57～19:33 D11～D14 實作、會審 FAIL 4 blocking（B1～B4）、修正與複審會審通過結案（自 LLM_MEMORY〈C〉移入減重 >16 KB）
2026-12-10｜#D8 #規格 #減重｜§24｜B0.1 會審流程、B0.2 輸出契約、B0.3 執行環境原文(已定案落地並收錄於 COMPONENT_MAP，自 LLM_MEMORY〈B〉移入減重 >16 KB)
2026-12-10｜#D11 #D12 #規格｜§23｜B0.7 啟動流程、B0.10 多方盲抽、B0.11 統一代號規格原文＋16:02 D12 定案日誌(D13 取代；自 LLM_MEMORY〈B〉移入減重 >16 KB)
2026-12-10｜#D11 #plan｜§22｜15:50 D11 多方盲抽定案(規劃見 LLM_MEMORY B0.10；自〈C〉移入減重 >16 KB)
2026-12-09｜#D50 #P4 #會審 #結案｜§21｜16:50～20:45 D50 P4 `runs.jsonl` 實作與會審通過(2026-12-10 自 LLM_MEMORY〈C〉移入減重 >16 KB)
2026-12-09｜#D10 #marker #審閱 #結案｜§20｜14:16～15:25 D10 user 實測簽結、`models_file_from_marker()` 實作與跨模型審過(自 LLM_MEMORY〈C〉移入)
2026-12-09｜#D10 #tier #結案｜§19｜13:52 D10 `--tier/--effort` 實作交接原文(14:16 user 實測簽結；自 LLM_MEMORY〈C〉移入)
2026-12-09｜#D2 #風險 #deny #結案｜§17｜B0.4 D2 修憲軌跡、B0.5 風險、B2/B3 完成項、12-03 08:53～09:02 三筆日誌(自 LLM_MEMORY 搬入減重)
2026-12-02｜#agy #權限 #1A #審閱｜§16｜14:17 agy 寬權限＋拒權重試糾正(2026-12-03 08:53 審閱通過；自 LLM_MEMORY〈C〉移入)
2026-12-02｜#結案 #agy #同步｜§15｜13:23 user 結案 `7cd4bc3..50ccce6` 並同步母倉 skill(2026-12-03 自 LLM_MEMORY〈C〉移入)
2026-12-02｜#agy #權限 #denied｜§14｜13:18 `agy -p` `--settings` 唯讀放行＋`denied_actions` 診斷(13:23 user 結案；自 LLM_MEMORY〈C〉移入)
2026-12-02｜#agy #權限 #異常｜§13｜13:09 補記 `agy -p` 跨倉 `--add-dir` 無 `structured_output` 實戰異常(自 LLM_MEMORY〈C〉移入)
2026-12-02｜#add-dir #結案｜§12｜11:21 免審結案、11:39 `--add-dir` 透傳實作與 11:43 user 結案(自 LLM_MEMORY〈C〉移入)
2026-12-02｜#D2 #v20 #skill｜§11｜11:15～11:20 D2 修憲草案、skill 單向同步契約與升 Online v20(11:21 user 免審結案；自 LLM_MEMORY〈C〉移入)
2026-12-02｜#審閱｜§10｜11:11 new session 審 `5d64730..9d92756`(step 5 台帳)通過(自 LLM_MEMORY〈C〉移入)
2026-12-02｜#build #V9 #V11｜§9｜11:09 step 5 實模型端到端＋agy 宿主巢狀通過(11:11 審過；自 LLM_MEMORY〈C〉移入)
2026-12-02｜#build #原型 #審閱｜§8｜11:01 修 2 缺陷＋補 5 test、11:02 AGY 重審 `c7b0311..8610876` 通過(自 LLM_MEMORY〈C〉移入)
2026-12-02｜#build #原型 #審閱｜§7｜10:54 AGY 跨模型審 `c7b0311..90625fe` 不通過(2 缺陷，已於 11:01 修復、11:02 重審通過；自 LLM_MEMORY〈C〉移入)
2026-12-02｜#build #原型 #待審｜§6｜10:49 B3 原型 step 1～4 交接原文(待審已移 LLM_MEMORY〈阻塞點〉；自 LLM_MEMORY〈C〉移入)
2026-12-02｜#build #V7-V10 #審閱｜§5｜10:31～10:36 審 `884674e..cfce1a2` 過、切 build、V7～V10 實測、AGY 審 `cfce1a2..64f5bbc` 過(自 LLM_MEMORY〈C〉移入)
2026-12-02｜#V6 #B0.7 #審閱｜§4｜10:17～10:21 AGY 審 `394d36a..63af680` 通過、V6 通過、B0.7 定案與減重(自 LLM_MEMORY〈C〉移入)
2026-12-02｜#整理 #V1-V5 #B0.6 #B0.8 #審閱｜§3｜10:06～10:16 工作包整理、V1～V5 實測、B0.6/B0.8 裁定與審閱通過(自 LLM_MEMORY〈C〉移入)
2026-12-02｜#D9 #B0.7 #審閱｜§2｜09:53～10:03 D9 手挑模型＋強度、B0.7 啟動流程草稿、V1～V6、AGY 審通過(自 LLM_MEMORY〈C〉移入)
2026-12-02｜#建倉 #D1-D8 #審閱｜§1｜08:30～09:49 建倉、D8 定案、4A 與跨模型審閱(自 LLM_MEMORY〈D〉移入)

## 1. 2026-12-02 建倉至 4A 審結

- **2026-12-02 09:46～09:49（他倉補件審結）**：09:46 審 `ko-cli` `5ad0324..ac97231` 過（`4bb9333`）、`CLI_IDE_Setting` `f85e73b..4a82cc9` 過（`2cd4861`）、`Development_Learning_Notes` 根 `README.md` 刪舊 `ko-cli/` 列（`262c53f`）；09:49 AGY 審 `ko-cli` `ac97231..4bb9333`（M5 筆電條件）過（`e53fa57`）。五處無待審。

- **2026-12-02 09:36～09:38（4A 後段與跨模型審）**：AGY 完成 4A 後段：D2 寫母倉 `修憲提案.md`（`e21120f`）、`ko-cli` 拆獨立私有倉 `lee18-in/ko-cli`（`5ad0324`）並反向登記（`16b1d1a`、`20a8fe4`）、本 dir `COMPONENT_MAP.md` §1.1 指新倉。09:38 new session 審 `e21120f..041c6b9` 通過；順審他倉：`ko-cli` 漏紅線、`CLI_IDE_Setting` 死連結，已於 09:46～09:49 補件審結。

- **2026-12-02 09:17～09:24（B0.2/D5 複審通過與 4A 前段）**：09:17 跨模型審 `7ecd8ea..d64abf1` 通過（B0.2 3 schema＋`final.json`、D5 `sources`、減重無漏）；遺留 3 項 build 非阻塞建議：①`status` 單值無法同表 `degraded`＋`converged` ②單側降級後接力規則未定 ③build 首項須加測宿主（`agy`/`claude`）內巢狀啟動對側 CLI。09:24 完成 4A 前段三處跨模型審閱全通過：母倉 `4586a00..7ecd8ea`（`99ba812`）、`CLI_IDE_Setting` `53ab1da..1c2c5ad`（`9199a8f`）、`MAC` `11f98ca..53ab1da`。
- **2026-12-02 08:58～09:14（D8 定案與兩輪審修）**：08:58 修補 08:47 初審矛盾（`COMPONENT_MAP` §0/§3 Carbon 無 xhigh、`README`）並依 user 09:01～09:05 改裁定案 D8 單一接力流程；09:07 跨模型審揪出 B0.2 `final` schema 與 D5 殘留舊流程矛盾；09:14 依 user 1A 修妥並減重，已於 09:17 跨模型審閱通過（`cb50f37`）。
- **2026-12-02 08:30～08:47（建倉與初審）**：於母倉下建 Branch A Online 子工作流 `Model_Council/`（6 檔，`AGENTS.md` v19 與母倉逐 byte 相同，沿用母倉 `core.hooksPath=scripts/hooks`）；user 裁定 D1～D7 與 4A；實查本機 CLI 與他 repo（`pull --ff-only` 至 `1c2c5ad`）寫入 `COMPONENT_MAP.md`。08:47 跨模型初審 `7ecd8ea..292c787` 判不通過（`COMPONENT_MAP.md` §0 與 `README.md` 矛盾 D3/D5，另有 Carbon xhigh 等小瑕疵），已於 08:58 全部修補並於 09:07 確認。

## 2. 2026-12-02 D9 與 B0.7 草稿

- **2026-12-02 10:03**：AGY new session 跨模型審 `f73a8af..8f0e7d8` 通過；3 項非阻塞(B0.3 舊文、`COMPONENT_MAP` §1/§2 漏、ARCHIVE 排序)已於 10:06 整理修妥。
- **2026-12-02 09:57**：新增 B0.7 啟動流程(觸發→清單→選模型→選強度→確認→預檢)、V1～V6 驗證清單、開工閘門；實查 `agy models`／兩 CLI `--help` 寫 `COMPONENT_MAP.md` §3。10:01 user 裁: 排除 orchestrator、預檢只比清單、附挑選四原則、預設存每機 `~/.config/agent-council/defaults`(初值 opus/medium＋neon-high)。10:03 AGY 跨模型審 `f73a8af..8f0e7d8` 通過。
- **2026-12-02 09:53**：user 裁 D9：每次手挑 C、A 模型(廠商每月改版改名)；後補強度亦手挑、觸發後兩段選項。

## 3. 2026-12-02 開工前整理、V1～V5 實測與 B0.6/B0.8 裁定

- **2026-12-02 10:14～10:16**：Claude Code new session 審 `1f471e9..394d36a` 通過；跑 V1～V5 實測記入 `COMPONENT_MAP` §4／§3-4，B0.3 改 A 側禁傳 `--effort`；10:16 user 裁 B0.6(1A final 拆 `status`＋`degraded`、2A 單側降級直出 final 禁自審)與 B0.8(3A C 側清單只列 `opus`/`sonnet`＋自填、4A C 側呼叫前驗 effort＋後驗 `modelUsage`)，併入 B0.2/B0.3/B0.7；後續審閱見 §4。
- **2026-12-02 10:06**：開工前工作包整理：B 區刪修訂履歷與空項、B0.3 對齊 B0.7、撈回 `ARCHIVE` 遺留 3 項(B0.5-4 巢狀啟動、B0.6 兩待定)；`COMPONENT_MAP` §1/§2/§3 同步去重；`ARCHIVE` §1 改降序。

## 4. 2026-12-02 V6 與 B0.7 定案

- **2026-12-02 10:21**：AGY 於 `agy` 互動 session 實測 V6 選單工具通過；user 裁 B0.7 定案；順修 `COMPONENT_MAP` §3-2、B2 閘門；移除已併入 B0.6/B0.8；10:31 Claude Code new session 審 `884674e..cfce1a2` 通過(`87d8a3a`)。
- **2026-12-02 10:17**：AGY new session 審 `394d36a..63af680` 通過；2 項非阻塞(§3-2 舊文、B2 閘門)已於 10:21 修妥。

## 5. 2026-12-02 切 build 與 V7～V10

- **2026-12-02 10:36**：AGY new session 審 `cfce1a2..64f5bbc` 通過(`c7b0311`)；3 項非阻塞(`COMPONENT_MAP` §0 階段/§4 順序、〈D〉順序、`ARCHIVE` §3/§4 重複)已於 10:49 清。
- **2026-12-02 10:35**：user 10:32 明示切 `[build]`；V7～V10 CLI 實測入 `COMPONENT_MAP` §3-3/§4(plan 模式未寫 cwd、`--json-schema` 生效、Claude Code 宿主巢狀 OK、單次耗時/token)；發現 repo 外 plan 檔副作用、`claude -p` 須 `< /dev/null`。
- **2026-12-02 10:31**：Claude Code new session 審 `884674e..cfce1a2` 通過(`87d8a3a`)；非阻塞: ARCHIVE §3/§4 重複 10:17 摘要(10:45 去重)。

## 6. 2026-12-02 B3 原型 step 1～4

#### 2026-12-02 10:49 [build] Claude Code (Opus 5.5)

- 完成了什麼: ①整理: 10:31/10:35 日誌移 `ARCHIVE` §5、覆寫基準 `c7b0311`、清 10:36 三項非阻塞 ②B3 原型 step 1～4: `council.sh`(sh 薄殼)＋`lib/council.py`(list/defaults/check/run，盲抽平行→C 合併→A/C 接力→停止判定→`final.json`/`final.md`)＋`schemas/` 3 份＋`prompts/` 3 份＋`tests/`(假 CLI)＋`.gitignore`；`COMPONENT_MAP` §0/§1/§2 補 build/test 指令、契約、實作細則。為何: 依 B3。
- 驗證方式: `python3 -W error::ResourceWarning -m unittest discover -s tests` 18 項 OK；實 `agy` 零額度 `council.sh list`/`check` 正確(排除 claude-*/orchestrator、錯 effort/haiku rc=2)；實模型 `run` **未驗**。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff c7b0311..HEAD -- Model_Council` 核 `lib/council.py` 流程是否合 B0.1～B0.3(停止判定、降級、unresolved 取法、plan 檔改「移入 workdir」而非刪)、test 覆蓋。等待 new session（或 /clear 清空 context，建議換模型）審閱；審後經 user 同意跑 step 5(最便宜組合 sonnet/low＋neon-low 實打 1 題，5～9 次呼叫)，並補驗 `agy` 宿主巢狀。
- 地雷警告: 實模型 JSON 形狀僅依 V8 推定(`structured_output`/`modelUsage`/`is_error`)；`agy` 是否同樣受 `--json-schema` 嚴格約束未驗，script 已自驗兜底；未 `push`。

## 7. 2026-12-02 原型初審不通過（已於 11:01 修復、11:02 重審通過）

- **2026-12-02 10:54**：AGY new session 審 `c7b0311..90625fe` 不通過(`c44effc`)：①Turn 1 A 未附 `drafts["gemini"]`(違 D5) ②`render()` 連環 `str.replace()` 污染佔位字串；另提 3 項非阻塞(補 3 test、降級橫幅前空行、逾時訊息對齊 `timeout+30`)。已於 11:01(`8610876`)全數修妥並於 11:02 重審通過。

## 8. 2026-12-02 原型修復與重審通過

#### 2026-12-02 11:02 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: new session 跨模型審 `c7b0311..8610876 -- Model_Council`(原型＋11:01 修復)**通過**；覆寫基準 `8610876`、清〈阻塞點〉；10:54 移 `ARCHIVE` §7。核過：①Turn 1 A 經 `{first_turn_ref}` 附 gemini 原稿＋v1 sources(後續棒不附，合 D5) ②`render()` 單次 `re.sub`＋lambda 無連環替換污染 ③10:54 3 項非阻塞全清(23 test、降級橫幅前空行、逾時訊息 `timeout+30`) ④流程/停止/降級/3 schema/CLI 旗標/plan 檔移入/`COMPONENT_MAP`/`ARCHIVE` 合 B0.1～B0.3、B0.7、D1～D9，僅動本 dir。
- 驗證方式: `hooksPath=scripts/hooks`；`diff --stat/--check` clean；`sh -n council.sh` 過；`unittest` 23 項 OK；實 `agy` 零額度 `list`/`check` 過；`git check-ignore -v lib/__pycache__/` 命中 `.gitignore:1`。
- 下一個 agent 該做什麼: 待 user 同意後跑 step 5(sonnet/low＋neon-low 實打 1 題，5～9 次呼叫)驗實模型 JSON/`--json-schema`/plan 檔移入，並補驗 `agy` 宿主巢狀(V9)。
- 地雷警告: 實模型 `run` 與 `agy` 宿主巢狀未驗；未 `push`。

#### 2026-12-02 11:01 [build] Claude Code (Opus 5.5)

- 完成了什麼: 依 user「審 修」裁示(new context 複核 10:54 兩缺陷屬實後)修: ①`lib/council.py` Turn 1 prompt 經新佔位 `{first_turn_ref}` 附 gemini 原稿＋v1 sources(D5 首棒查漏)；②`render()` 改單次 `re.sub`，值內佔位字串不再遭污染；併清非阻塞: 降級橫幅前補空行、逾時訊息改 `timeout+30`；補 5 test(render 污染、首棒附原稿、merge 連敗降級、T5 blocking＋T6 無異議、無異議偷改 draft)。`COMPONENT_MAP` §0/§1/§2 同步。10:49 日誌移 `ARCHIVE` §6 防破 16 KB。
- 驗證方式: `python3 -W error::ResourceWarning -m unittest discover -s tests` 23 項 OK；`git stash` 回舊 code 跑 → 新 test 3 項 FAIL(首棒、merge 橫幅、render)，證 test 有效；`git diff --check` clean；實模型 `run` 未驗。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff c7b0311..HEAD -- Model_Council`(含 10:49 原型全量＋本次修復)，核 B0.1～B0.3 合規、首棒 prompt 內容、`render()` 正確性、test 覆蓋。等待 new session（或 /clear 清空 context，建議換模型）審閱；審過經 user 同意跑 step 5。
- 地雷警告: 基準維持 `c7b0311`(前審未過，不覆寫)；未 `push`。

## 9. 2026-12-02 step 5 實模型端到端

#### 2026-12-02 11:09 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 指示於 `agy` 宿主實跑 step 5 端到端(`sonnet/low`＋`gemini-4-neon-low`，POSIX `sh` 暫存檔清理題)一次通過(rc=0、`converged`、1 輪 5 呼 0 重試、~130 s)，同時補驗 V9 `agy` 宿主巢狀啟動兩側 CLI 通過；結果記入 `COMPONENT_MAP` §2/§4(V9/V11)，勾選 B3 原型里程碑，temp workdir 已清。為何: 完成 B3 step 5 與 V9 缺口驗證。
- 驗證方式: `sh council.sh run --model-c sonnet --effort-c low --model-a gemini-4-neon-low --brief /tmp/council-e2e-brief.md --id e2e-20261202-1106 --timeout 180` rc=0、`status=converged`、`degraded=None`、5 呼皆首呼過 schema、`modelUsage=['claude-sonnet-5-5']`、C 3 呼折算 ~$0.65、Turn 1 A 比對 `GEMINI 原稿` 提 T1.1 suggest；`git status -s` clean、`~/.claude/plans/` 無新增；`/tmp/council/e2e-20261202-1106` 與 brief 已刪。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 5d64730..HEAD -- Model_Council`，核 `COMPONENT_MAP` §2/§4(V9/V11)與 B2/B3 勾選是否與實測一致。等待 new session（或 /clear 清空 context，建議換模型）審閱；審後與 user 確認下一步(D2 修憲草案或 skill 化)。
- 地雷警告: 實測僅涵蓋收斂路徑，降級/滿 6 棒路徑仍僅假 CLI 驗；未 `push`。

## 10. 2026-12-02 step 5 台帳審閱通過

#### 2026-12-02 11:11 [build] Claude Code (Opus 5.5)

- 完成了什麼: new session(/clear 後)審 `5d64730..9d92756 -- Model_Council`(11:09 step 5 台帳更新)**通過**；覆寫基準 `9d92756`；11:01/11:02 日誌移 `ARCHIVE` §8 防 `LLM_MEMORY` 破 16 KB。核過：①僅動 `LLM_MEMORY`/`COMPONENT_MAP` 文件，無 code 改動 ②V9/V11 台帳、§2「V11 已驗」、B2/B3 勾選與 11:09 日誌所述實測一致 ③V11「prompt 禁建 plan 檔」對應 `prompts/{draft,merge,review}.md` 第 4 行確有明令。
- 驗證方式: `hooksPath=scripts/hooks`；`unittest` 23 項 OK；`~/.claude/plans/` 空、`/tmp/council` 無殘留；V11 實跑數據(rc/費用/秒數)本 session 未重跑，依 11:09 紀錄。
- 下一個 agent 該做什麼: 與 user 確認下一步：B3 D2 修憲草案，或 B4 `agent-council` skill 化(搬母倉需 user 授權，D7)。
- 地雷警告: 降級/滿 6 棒路徑仍僅假 CLI 驗；未 `push`。

## 11. 2026-12-02 D2 修憲草案、skill 單向同步與升 v20

#### 2026-12-02 11:20 [build] Claude Code (Opus 5.5)

- 完成了什麼: 依 user 授權照推薦執行：B0.4 草案逐字落地母倉 Online v20(D47，母倉另 commit)；本 dir `AGENTS.md` 經 `workflow_upgrade` 升 v20；B0.4/D2 狀態改已生效；B0.4 說明 4A 搬 `修憲草案.md` 改為直接升版。
- 驗證方式: 本 dir `AGENTS.md` 與母倉逐 byte 相同(`cmp`)；unittest 23 OK。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 19fd11b..HEAD -- Model_Council`，並審〈阻塞點〉`02dcbe9..19fd11b`；新 session 可試用 `[會審]` 依 v20 `Council Review` 條審母倉 v20 批次(模型＋強度須 user 挑)。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: `LLM_MEMORY.md` 近 16 KB，下一手先封存；未 `push`。

#### 2026-12-02 11:15 [build] Claude Code (Opus 5.5)

- 完成了什麼: 依 user「全 A 開工」(1A/2A/3A/4A)寫 D2 修憲逐字草案(Online v20 §2.1 新增 `Council Review` 條＋`No Self-Review` 例外括號)入 B0.4；B0.5 刪已解風險；11:09 日誌移 `ARCHIVE` §9。依 user「改寫母倉 SKILLS」，原型維持本 dir 為 SSOT，由母倉 `sync_skills.sh` 單向同步至 `skills/agent-council/`(D7 搬遷改採同步，避免雙份維護；母倉側另 commit，含 4 test＋依 user 授權部署本機 5 目錄)；`COMPONENT_MAP` §1 加 skill 發佈契約。
- 驗證方式: 草案為純文字未驗；`unittest` 23 項 OK(本 dir code 未改)。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 02dcbe9..HEAD -- Model_Council`，核 B0.4 草案是否合 D2/D8/D40、1A 是否與 `No Self-Review` 精神衝突、Pass/Fail/degraded 判準是否與 `final.json` 契約一致。等待 new session（或 /clear 清空 context，建議換模型）審閱；審過再經 user 授權搬母倉 `修憲草案.md`。
- 地雷警告: 修憲未生效前會審**不得**當 §2.1 審閱用；未 `push`。

## 12. 2026-12-02 免審結案與 `--add-dir` 透傳

#### 2026-12-02 11:43 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: user 於 11:42 明示「結案」→ 記 `使用者已審閱結案`，涵蓋 `a8c8c7e..8ed2996`(`--add-dir` 透傳與 2 項 test)；清〈阻塞點〉，覆寫基準 `3fff7ba`。
- 驗證方式: 純 `LLM_MEMORY.md` 更新；前筆 25/25 unittest 結果已於 `8ed2996` 驗過。
- 下一個 agent 該做什麼: 無。
- 地雷警告: 未 `push`。

#### 2026-12-02 11:39 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 實戰跨 repo 會審查出 `agy -p --mode plan` 讀工作區外檔案觸發 `user denied permission for read_file(...)` 致無 `structured_output`；依 user 1A 於 `lib/council.py`、`council.sh` 新增可重複 `--add-dir <dir>`(啟動前驗存在、轉絕對路徑、透傳 `claude` 與 `agy`)，補 2 項 unittest(`test_add_dir_forwarded`、`test_add_dir_missing_rejected`)，並記地雷與契約入 `COMPONENT_MAP.md` §0/§1/§3-6。將 11:15/11:20 移入 `ARCHIVE.md` §11 防破 16 KB，並修復 11:21 條目誤落 HTML 註解內。
- 驗證方式: `hooksPath=scripts/hooks`；`python3 -m unittest discover -s tests -v` 25/25 OK；`git diff --check` 過；實模型跨 repo `--add-dir` 尚未實跑。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff a8c8c7e..HEAD -- Model_Council`，核 `--add-dir` 參數驗證、兩側 CLI 透傳位置與 2 項 test；審過後依 user 授權於母倉跑 `sh scripts/sync_skills.sh`＋`--check` 及 `install_local_skills.sh` 刷新 skill 副本。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 母倉 `skills/agent-council/` 與 `~/.gemini/config/skills/agent-council/` 尚未同步(依 §4 不越界)；未 `push`。

#### 2026-12-02 11:21 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 於 11:21 明示「不審了…我就相信你了」→ 記 `使用者已審閱結案`(user 明示免審結案，**未經實際審閱**)，涵蓋 本 dir `02dcbe9..00c911a`(D2 草案、skill 發佈契約、升 v20)；清〈阻塞點〉，覆寫基準 `91f61c0`。
- 驗證方式: 純 `LLM_MEMORY.md` 更新；結案範圍內最後一次全套 test 見前筆紀錄。
- 下一個 agent 該做什麼: 無；可擇一實戰 `[會審]` 驗 v20 `Council Review` 流程，或補測降級／滿 6 棒實模型路徑。
- 地雷警告: 上列改動未經獨立審閱即結案；日後若發現 v20/`agent-council` 缺陷依一般 `[maintain]` 流程修；未 `push`。

## 13. 2026-12-02 13:09 `agy -p` 跨倉異常補記

#### 2026-12-02 13:09 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 user 授權跨倉補記實戰異常：11:47 於 `~/Github/ko-cli` 跑 `sh ~/.gemini/config/skills/agent-council/council.sh run --model-c opus --effort-c medium --model-a gemini-4-neon-high --brief /tmp/council-brief-cli-ide-setting.md --id cli-ide-setting-cleanup --add-dir /Users/leeandy/Github/Development_Learning_Notes/CLI_IDE_Setting`，C 側正常完成，**A 側（`gemini-4-neon-high`）連續 2 次失敗：`無 structured_output`**，致 `status=unresolved`、`degraded=gemini`（rounds=0、calls=3）。已將 11:21～11:43 舊日誌封存入 `ARCHIVE.md` §12 防破 16 KB。
- 驗證方式: `hooksPath=scripts/hooks`；實測 `council.sh run` stderr 紀錄兩次 `Gemini(A) 01-draft-gemini 失敗：無 structured_output`（`/tmp/council/cli-ide-setting-cleanup` 已依 skill 規範於寫回雙倉後刪除，未讀中間 `turns/` JSON）；`git diff --check` 過；本檔 <16 KB。
- 下一個 agent 該做什麼: 在本 dir 實測復現 `agy -p --model gemini-4-neon-high --mode plan --output-format json --json-schema schemas/draft.json --add-dir <外目錄>`（對照不帶 `--add-dir`、檢查 `agy` 對 `--add-dir` 實效、schema 輸出或 `response` 內容），定位並修復 A 側無 `structured_output` 根因；修後同步母倉 skill 與本機安裝。
- 地雷警告: 本次僅補記故障現象，未動 code（免審）；未 `push`。

## 14. 2026-12-02 13:18 `agy -p` 唯讀放行與 denied_actions 診斷

- **原標題**：2026-12-02 13:18 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 調閱 11:47 兩次失敗 `agy` transcript 並實測復現，確認根因：`agy -p --mode plan` 遇未授權 `read_file`（跨出 `--add-dir` 讀母倉）或複合 `run_command` 會直接中止並回 `rc=0`＋`denied_actions`＋無 `structured_output`（詳見 `COMPONENT_MAP.md` §3-6）。修正：①`lib/council.py` 呼叫 `agy` 加 `--settings '{"permissions":{"allow":["read_file(*)"]}}'`、`_once()` 優先檢查 `denied_actions` 並將非空 `stderr` 存 `turns/<tag>.err.txt`；②`prompts/{draft,merge,review}.md` 指示優先 `read_file`、避免複合 shell 指令；③補 `tests/test_council.py` 與 `fake_cli.py`（共 26 項）及 `COMPONENT_MAP.md` §3-6/V12。
- 驗證方式: `hooksPath=scripts/hooks`；`python3 -m unittest discover -s tests -v` 26/26 OK；實測 `agy -p` 帶 `--settings` 跨倉 `read_file` 成功回 `structured_output`、temp dir 試寫檔 0 新檔（V7 維持）；無 `--settings` 拒權實測確回 `denied_actions`；`git diff --check` 過。
- 下一個 agent 該做什麼: 本次改動需要審閱：`lib/council.py` `--settings` 與 `denied_actions`/stderr 處理、`prompts/*.md` 規則與 26 項測試。等待 new session（或 `/clear` 清空 context，建議換模型）審閱；通過後依 user 授權於母倉跑 `sh scripts/sync_skills.sh`＋`--check` 並重裝本機 skill。
- 地雷警告: 本次未動母倉 `skills/agent-council/`（須授權且待審閱後同步）；未 `push`。

## 15. 2026-12-02 13:23 user 結案與母倉同步

#### 2026-12-02 13:23 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: user 於 13:23 明示「直接推 當我看過 我直接測最準」→ 記 `使用者已審閱結案`，涵蓋 `7cd4bc3..50ccce6`（`agy -p` `--settings` 唯讀放行與 `denied_actions`/stderr 診斷），覆寫基準 `50ccce6`；並依 user 前輪指示已於母倉跑 `sync_skills.sh`（`--check` 全過）與 `install_local_skills.sh` 刷新本機 symlink。13:09 舊日誌封存入 `ARCHIVE.md` §13 防破 16 KB。
- 驗證方式: 純記憶更新（免新審閱）；前筆 `50ccce6` 26/26 unittest 與 V12 實測結果沿用有效；`git diff --check` 過；本檔 <16 KB；準備推送 `origin/main`。
- 下一個 agent 該做什麼: 無（待 user 實測；母倉 `skills/agent-council/` 4 檔同步變更留在工作樹，需於母倉根另行提交推送）。
- 地雷警告: 依 §4 未改動母倉 `LLM_MEMORY.md`，故母倉 `skills/agent-council/` 4 檔尚未提交。

## 16. 2026-12-02 14:17 agy 寬權限與拒權重試

#### 2026-12-02 14:17 [build] Claude Code (Opus 5.5)

- 完成了什麼: 根治 A 側 `denied_actions=command` 降級：①`lib/council.py` `AGY_PLAN_SETTINGS` 改放行 `read_file(*)`＋`command(*)`，`AGY_DENY_COMMANDS` 黑名單擋破壞性指令(user 14:1x 裁 1A，接受 `python3`/`find -delete` 可繞之風險)；②`call()` 首呼拒權時重試 prompt 附 `DENIED_RETRY_HINT`；③`prompts/*.md` 改允許唯讀終端查詢、嚴禁寫/刪/改 git；④+2 test。為何改見 `COMPONENT_MAP.md` §3-6/V13。舊 13:18 日誌移 `ARCHIVE.md` §14。
- 驗證方式: `python3 -m unittest discover -s tests` 28/28 OK；V13 `agy` 權限實打＋2 次實機 `council.sh run`(A=`gemini-4-neon-medium`)皆 converged、A 側 0 `denied_actions`；母倉 `sync_skills.sh --check` 過。
- 下一個 agent 該做什麼: 本次改動需要審閱：`AGY_PLAN_SETTINGS` 黑名單完整度、`_once()` 回傳改 3-tuple 與 `call()` 重試、prompt 措辭、28 test。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: A 側放行 command 後 plan 模式不再擋寫，非唯讀沙箱；母倉副本已提交 `e035dad` 並依 user 授權帶待審推送(push≠審結)；user 明示不改全域 `~/.gemini/antigravity-cli/settings.json`(平日以 YOLO 參數啟動 `agy`)，會審僅靠 script 自帶 `--settings`。

## 17. 2026-12-09 自 LLM_MEMORY 搬入(減重 >16 KB)

#### B0.4 憲法相容與 D2 修憲(已生效 Online v20，user 2026-12-02 裁 1A/2A/3A/4A＋授權照推薦執行)

- 寫入權: 只主 session 寫檔與 commit；C 側 plan 擋寫，A 側放行 command 後非唯讀沙箱(僅 prompt＋黑名單約束，`COMPONENT_MAP.md` §3-6)。
- 裁定: 1A 寫 code 之 session 可經 user 觸發自啟會審(只轉交 brief、照抄結論)；2A 不過＝照 §2.1 Fail 停手待裁、禁自修；3A 僅改 Online(LOCAL 無 git diff 作 brief，維持 v13)；4A 草案寫此處；實際未建 `修憲草案.md`，直接升版(D47)。
- 單一真相源(D40): 規則只寫憲法 §2.1；`agent-council` SKILL.md 只引 §2.1，**禁**重抄判準。
- 條文: 逐字已落地母倉 Playbook Online v20 模板 1 §2.1(`Council Review` 條＋`No Self-Review` 例外括號)；以該處為準，此處不重抄。
- 版本: Online v19→v20(D47，2026-12-02 已升並全倉同步)；LOCAL v13 不動。

#### B0.5 風險

1. 訂閱額度與限流未量測；`agy` 內 Claude 額度少(D4 已迴避)。
2. C 合併偏袒自家稿 → `sources`＋A 首棒查漏(已實作)。
3. (已解) plan 模式擋寫檔 V7、宿主巢狀 V9 均過。

#### B2. 短期目標(本週)

- [x] 開工閘門: V1～V6 實測(記 `COMPONENT_MAP.md` §4)＋B0.6/B0.8 裁定＋B0.7 定案
- [x] user 切 [build] 後首項 CLI 實測: plan 模式擋寫檔、`--json-schema` 生效、巢狀啟動、單次額度消耗(V7～V10；V9 `agy` 宿主已於 V11 補驗通過)

#### B3. 中期目標(本月)

- [x] [build] 本 dir 原型 `council.sh`＋3 份 schema＋prompt 範本＋temp 回歸 test＋實模型端到端(V11)
- [x] D2 修憲提案 → 直接升 Online v20(D47，2026-12-02 11:21 user 免審結案)

#### 2026-12-03 09:02 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 於 09:02 明示「當我看過，改了測，有問題遇到再說」→ 記 `使用者已審閱結案`，涵蓋 `808367c..0efafa1`(agy deny 黑名單補 10 項)；覆寫基準 `b08daba`。
- 驗證方式: 純 `LLM_MEMORY.md` 更新；結案範圍最後一次 test 見前筆(28 OK／42 OK／`--check` rc=0)。
- 下一個 agent 該做什麼: 無；新 deny 項未經實機 `agy` 驗證，日後會審出現誤擋依 `[maintain]` 調整。
- 地雷警告: 未經獨立審閱即結案(user 明示)。

#### 2026-12-03 08:58 [build] Claude Code (Opus 5.5)

- 完成了什麼: 依 user「禁用清單依照建議做」於 `lib/council.py` `AGY_DENY_COMMANDS` 補 `cp`/`tee`/`sed`/`git pull`/`git cherry-pick`/`git revert`/`git am`/`git apply`/`git config`/`git worktree`(堵 08:53 審閱 suggest 所列改檔/改 git 狀態漏洞)；test 加 4 項 deny 斷言；`COMPONENT_MAP` §3-6 記代價；母倉 `sync_skills.sh` 同步副本。prompt 內 `python3` 範例未動(user 未令)。
- 驗證方式: unittest 28/28 OK；母倉 `sync_skills.sh --check` rc=0、`test_skills` 42 OK；未實機跑 `agy`(新 deny 項實效未驗)。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 808367c..HEAD -- Model_Council`，核新增 deny 項無誤擋必要唯讀查詢(`sed -n`/`git config --get` 被擋屬已知代價)、test 斷言與副本一致。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 依 user 1A 推送 `claude/tender-cannon-iapoju`(push≠審結)。

#### 2026-12-03 08:53 [build] Claude Code (Opus 5.5)

- 完成了什麼: ①new session 審閱 `881e723..808367c -- Model_Council`(14:17 `871a7d2` agy 寬權限＋拒權重試)→**通過**：`_once()` 全 return 改 3-tuple 無遺漏、唯一呼叫端 `call()` 已接；僅 `denied_actions` 時重試附 `DENIED_RETRY_HINT`(`{names}` 為唯一佔位符)；deny 黑名單合 user 1A 已接受風險；改動與 `COMPONENT_MAP` §3-6/V13 一致。②整理過時記憶：B0 改已定案、D2 審閱模式/B3/B4 標完成、B0.3/B0.4 舊「實效未驗/生效前」措辭更新；13:23／14:17 日誌移 `ARCHIVE.md` §15／§16；覆寫基準 `808367c`。
- 驗證方式: `hooksPath=scripts/hooks`(本雲端容器自檢補設)；unittest 28/28 OK；母倉 `sync_skills.sh --check` rc=0、`test_skills` 42 OK；`git diff --check` 過。
- 下一個 agent 該做什麼: 無。可選 suggest(未套用)：deny 補 `cp`/`tee`/`sed`/`git pull`/`git cherry-pick`/`git revert`/`git am`/`git apply`/`git config`/`git worktree`；prompt 範例移除 `python3`(黑名單已知繞道)。
- 地雷警告: A 側仍非唯讀沙箱(user 1A)；未 `push`。

## 19. 2026-12-09 D10 等級／強度實作

#### 2026-12-09 13:52 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 授權直接開工 D10：`lib/council.py` 加 `--tier S|A|B`、`--effort L|M|H|X`、`--models-file`，讀母倉 `config/models.json`，強度不支援逐側降級；`--effort-c`/`--model-*` 改非必填(明示優先)；`fable` 入 C 別名；`list` 列等級；test 28→36(+7 in-process、+1 subprocess)；Windows 免 WSL：`bin_argv()` 遇 `.py` 以 python 直跑(`fake_bin/{claude,agy}.py`，棄 `.cmd` 因 cmd.exe 拆多行參數)＋`fake_cli.py` 無 `st_rdev` 相容；強度白名單支援 side 層(Grok 整側 L/M/H)；記憶檔 >16 KB 減重(B0.4/B0.5/B2/B3/舊日誌移 `ARCHIVE.md` §17)。
- 驗證方式: Windows 全套 36/36 OK(基準 `594c03d` 同環境 18 FAIL)；實 `agy` 清單 `check --tier S/A/B` × `--effort X/H/L` 皆通過、S＋X 顯示 AC 降 H；母倉 `sync_skills.sh --check` rc=0。macOS 未跑。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 594c03d..HEAD -- Model_Council`，核 `apply_tier` 優先序、降級邏輯、`--effort` 無 `--tier` 擋下；於 macOS 跑全套 36 項。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 未 `push`；本機已重裝 skill 副本並設 `MODELS_FILE`(複製安裝必要，見 `COMPONENT_MAP.md` §2)；user 將自行實測會審。

## 20. 2026-12-09 D10 簽結與 marker 反推審結

#### 2026-12-09 15:25 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: new session 跨模型審閱 `1a82732..13cf835 -- Model_Council`（`models_file_from_marker()`＋1 test＋B0.9/D10 同步）→**通過**：查找序與 B0.9 一致、標記缺失回 None 不拋錯、Win `/c/` 轉換正確、母倉副本逐 byte 一致；清〈阻塞點〉、覆寫基準 `13cf835`。
- 驗證方式: macOS 27.2.1：`python3 -m unittest discover -s tests -v` 37/37 OK；實跑 `council.sh list` 與 `check --tier S --effort X`(AC 降 H)／`A M`／`B L` 全過。
- 下一個 agent 該做什麼: 無；實作母倉 D50 P4(`runs.jsonl`)時須加 env 覆寫隔離 unittest 防污染真實設定檔。
- 地雷警告: 僅本地提交未 `push`；`COMPONENT_MAP.md` §0 測項數 36→37、§1 `AGENTS.md` v19→v20 下次順修。

#### 2026-12-09 14:20 [build] Claude Code (Opus 5.5)

- 完成了什麼: 依 user「他機免手設、做完直推」：`find_models_file` 末段加 `models_file_from_marker()` 讀複製安裝標記 `.agent-workflow-source` 反推母倉對照檔(Windows 轉 `/c/`→`C:/`)；B0.9 查找序追加；`COMPONENT_MAP.md` D10 同步；+1 test。
- 驗證方式: `test_models_file_from_copy_marker` OK；母倉已裝副本無預設檔下 `list` 列三級；unittest 37 OK。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 1a82732..HEAD -- Model_Council`，核查找序與 B0.9 一致、標記缺失回 None 不拋錯。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 依 user 授權帶待審直推。

#### 2026-12-09 14:16 [build] Claude Code (Opus 5.5)

- 完成了什麼: user 於 14:16 明示「每一個等級都按過了當我測完」→ 記 `使用者已審閱結案`，涵蓋 `594c03d..1a82732 -- Model_Council`(D10 `--tier/--effort`、強度降級、`.py` 假 CLI)；new session 讀 diff 無異議；清〈阻塞點〉，覆寫基準 `1a82732`。
- 驗證方式: user 實機逐級(S/A/B)測；unittest 36 OK；母倉 `sync_skills.sh --check` rc=0。
- 下一個 agent 該做什麼: 無。
- 地雷警告: 未 `push`。

## 21. 2026-12-09 D50 P4 實作與會審結案

#### 2026-12-09 20:45 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依 §2.1 `Council Review`（`C=opus/medium`、`A=gemini-4-neon-xhigh`，`converged`、2 輪 6 呼、`degraded=None`）會審 `12529c7..HEAD -- Model_Council`（D50 P4 `runs.jsonl`）→ **會審通過（PASS，0 blocking）**：`append_run_log()` 僅於 run 前置通過後執行、best-effort、涵蓋正常／降級／exit 3／非預期例外、15 欄不含 brief、測試以 `COUNCIL_RUNS_FILE` 隔離、兩份 `lib/council.py` 與 `AGENTS.md` 逐 byte 一致。清〈阻塞點〉、覆寫基準 `a23ac05`；14:16～15:25 舊日誌封存 `ARCHIVE.md` §20。suggest（`CouncilError` 帶 `degraded`、`finally` 同步 `calls`、`HOME` 覆寫、`timeout=60`）未套用。
- 驗證方式: `agent-council` `d50-review-20261209-2025`（`final.md`）；純記憶／封存檔更新未改 code；已刪 `/tmp/council/` 與暫存 brief。
- 下一個 agent 該做什麼: 無（下次改 `COMPONENT_MAP.md` 前須先封存/分流，現 15,365 B >93%）。
- 地雷警告: 未 `push`；主倉同場會審未通過（B1/B2），不影響本 dir 結案。

#### 2026-12-09 16:59 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: 依會審定案實作 D50 Step 5（P4）：`lib/council.py` 新增 `append_run_log()`（`COUNCIL_RUNS_FILE` 覆寫、空字串停用、預設 `~/.config/agent-council/runs.jsonl`、15 欄緊湊 JSONL 不含 brief、`try/except/finally` 涵蓋正常／降級／兩側皆敗 `exit_code=3`／非預期例外 `exit_code=1`、best-effort 不中斷主流程）；`tests/test_council.py` 全案隔離並補 `RunLogTest` 4 案（37→41）；同步 `COMPONENT_MAP.md`（測項 41、v21、契約）。
- 驗證方式: `python3 scripts/run_tests.py` 5/5 PASS（`council` 41 OK、`sync` 11/11 OK）；`workflow_check.py` 本 dir 0 FAIL 0 WARN。
- 下一個 agent 該做什麼: 本次改動需要審閱：`git diff 12529c7..HEAD -- Model_Council`，核 `append_run_log()` 隔離、15 欄 schema 與例外不吞錯。等待 new session（或 /clear 清空 context，建議換模型）審閱。
- 地雷警告: 僅本地提交未 `push`。

#### 2026-12-09 16:50 [build] Antigravity (Gemini 4 Neon)

- 完成了什麼: D50 Step 0 前置瘦身：精簡〈D〉已全數移入 `ARCHIVE.md` §1～§19 之重複條列，將 `LLM_MEMORY.md` 由 15.9 KB 降至 <14 KB 預留 Step 5 空間；覆寫基準 `12529c7`。
- 驗證方式: 純 `LLM_MEMORY.md` 更新；所有歷史細節均已在同 dir `ARCHIVE.md` §1～§19。
- 下一個 agent 該做什麼: 執行 D50 Step 5（P4 `runs.jsonl`＋`COUNCIL_RUNS_FILE` 隔離測試）。
- 地雷警告: 僅本地提交未 `push`。

## 22. 2026-12-10 D11 定案日誌

#### 2026-12-10 15:50 [plan] Claude Code (Opus 5.5)

- 完成了什麼: user 15:4x 令「切 plan & 直接實作測試」→ 定案 D11 多方盲抽(B0.10)，隨即依 user 授權轉 `[build]`；覆寫基準 `77d8056`(無待審)。
- 驗證方式: 未驗證(純規劃)；codex/grok headless 已小額實打(見 B0.10)。
- 下一個 agent 該做什麼: 依 B0.10 實作＋test＋實模型 ACOG(盲抽 B/L、互審 A/L)。
- 地雷警告: grok 本機走 Cursor 代管推論，`--json-schema` 直接 rc=1。

## 23. 2026-12-10 B0.10／B0.11 規格原文(D13 取代)

#### B0.10 多方盲抽(D11；已定案；指令與參數由 D12/B0.11 取代)

- O/G CLI 呼叫細節與地雷見 `COMPONENT_MAP.md` §3-7。
- 失敗：O/G 敗(含重試)→略過、`final.json` `skipped_drafters`；A/C 盲抽敗沿用既有降級。呼叫量 AC 5～9、ACOG 7～11。

#### B0.11 統一會審代號(D12；已定案)

- 格式：`[會審 <抽組>抽 <審組>審]`，代號三碼＝方(a/c/o/g)＋等級(s/a/b)＋強度(l/m/h/x)；不分大小寫、空白可省、兩組順序不拘。
- 規則：抽組須含 a、c，o/g 選加，同方不重複；審組恰 a、c 各一(c 兼合併)；x 不支援即降級並列出。
- script：`council.sh check|run --spec "<代號串>"`(可含 `[`、`]`、`會審`)；不合法 rc=2 不呼模型→LLM 問 user；`--spec` 禁與 `--tier/--effort/--model-*` 併用；舊 `--tier/--effort` 僅留作 AC 低階參數(test/預設)，不再列為快捷詞。
- 只打 `[會審]`：LLM 列選項問組合(D9 每次手挑)。

#### B0.7 啟動流程(D9 細化；已定案)

```
0. 觸發  `[會審] <題目>`；可選帶 `C=<model>/<effort> A=<agy id>`，已帶者略過對應步驟
1. 清單  script 零 token 取: A 側 `agy models` 即時解析(過濾 `claude-*`(D4)與 `gemini-pro-orchestrator*`(非單一模型))；C 側無列模型指令(V4)，只列 `opus`/`sonnet`＋允許自填全名(`fable` 需另購額度、`haiku` 靜默換 sonnet)
2. 選模型 編號選項(1A/1B…)；Claude Code／agy 可用選單工具(V6)，其他宿主純文字編號；user 預設檔有效時該組排首位標「(預設)」仍須 user 確認，否則**禁**預選；附註挑選四原則(兩側等級對等、依難度同升降、C 側不弱於 A、不經 agy 呼 Claude)
3. 選強度 C 側 `--effort` low|medium|high|xhigh|max(V3: opus/sonnet 皆收)；A 側強度嵌於 id 後綴 → 先選家族(Neon/Carbon/Hydrogen)再選該家族實有後綴
4. 確認  顯示題目、兩側模型＋強度、預估 5～9 次呼叫 → user 確認才啟動
5. 預檢  script 只比對清單(零額度)，不合即退；**不**試打
```

- 預設檔: 每機 `~/.config/agent-council/defaults`(不進 git，改即生效免 commit)，鍵 `C_MODEL`/`C_EFFORT`/`A_MODEL`；初值 `opus`/`medium`/`gemini-4-neon-high`(Neon 較弱但便宜，以 high 補)。檔缺或值不在當下清單 → 視同無預設、提示失效，**禁**改用他模型。skill dir **禁**放(部署會覆蓋)。
- 觀察項: 實測若 Neon 幾乎每棒零 blocking(疑跟不上) → 改 Hydrogen 或 Neon xhigh。
- 開工前驗證: V1～V6 全數通過，結果見 `COMPONENT_MAP.md` §4／§3-4。

#### 2026-12-10 16:02 [plan] Claude Code (Opus 5.5)

- 完成了什麼: user 16:0x 令「切 plan & 直接實作」→ 定案 D12 統一會審代號(B0.11，取代 D11 參數)，轉 `[build]`。
- 驗證方式: 未驗證(純規劃)。
- 下一個 agent 該做什麼: 依 B0.11 實作 `--spec`＋test＋實模型；D11 審閱仍待 new session。
- 地雷警告: D11(`77d8056..f6ce37f`)未審即疊改，審閱範圍併計。

## 24. 2026-12-10 封存：B0.1～B0.3 原型規格原文（已落地，自 LLM_MEMORY〈B〉移入減重）

### B0.1 會審流程(D8；D13 起抽/審/合組成與收斂改依 B0.12)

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
7. 審閱模式(D2，Online v20 已啟用；判準以目標倉 §2.1 `Council Review` 條為準): brief 附 `git diff <基準>..HEAD`，終稿判 pass/fail，主 session 記錄
```

- 防來回改: 改回對方前棒因某 issue 所做修改，**須**提新 blocking issue 並引該 issue id 說明，否則禁改回。
- 輸入瘦身: 每棒只給 brief＋當前稿＋上一棒 issues；全歷史由 script 存 `/tmp/council/<題目id>/`，僅組 final 時用。
- 每棒獨立 context: script 每棒新起 `claude -p`/`agy -p` 程序，**禁**用 `--continue`/`--resume` 等接續旗標。
- 主 session 只讀 `final.md`，**禁**讀中間各棒 JSON(防主 context 膨脹)。
- 附件門檻(暫定，build 實測後調): brief 附 diff/file 合計 > 50 KB → 改附 `git diff --stat`＋相關 hunk 摘要＋file path 清單，模型需全文自行唯讀查閱。
- 呼叫量: 最少 5 次(2 抽＋1 合＋2 棒)；上限 9 次(2＋1＋6)。僅架構設計、難解 bug、審閱用，小修禁開。

### B0.2 輸出契約

- **模型輸出(3 份 JSON schema，經 `--json-schema` 強制；驗證失敗＝該呼叫失敗)**:
  - `draft`: `{conclusion, rationale[], risks[], unverified[]}`
  - `merge`(C 合併 v1): 同 `draft` 加 `sources:[{point, from: claude|gemini|both}]`
  - `review`(每棒審改): `{issues:[{id, severity: blocking|suggest, target, reason}], changes:[{issue_id, change}], draft:{同 draft}}`；每筆 change **須**對應 blocking `issue_id`；`suggest` **禁**套用；無 blocking **禁**改稿。
- **script 組裝(不呼模型)**:
  - `final.json`: `{status: converged|unresolved, degraded: null|claude|gemini, rounds, final_draft:{同 draft}, sources[], issues_log[], unresolved_blocking[], suggestions[]}`；`degraded` 記失敗側，非 null 時 `final.md` 開頭**須**標「單側結論，非雙方共識」。
  - `final.md`: 由 `final.json` 渲染供主 session 讀；開頭**須**記本次兩側模型＋強度。

### B0.3 執行環境

- `council.sh` 必填參數: `--model-c <id>`、`--effort-c <lv>`、`--model-a <agy id>`(A 側強度嵌 id 後綴)；缺則報錯退出，**禁**自帶預設。A 側**禁**另傳 `--effort`(V2: 與後綴衝突即報錯)。
- CLI 呼叫形(實效 V7～V13 已驗；A 另帶 `--settings` 權限 JSON，見 `COMPONENT_MAP.md` §3-6):
  - C: `claude -p --model <id> --effort <lv> --permission-mode plan --output-format json --json-schema <s>`
  - A: `agy -p --model <id> --mode plan --output-format json --json-schema <s> --print-timeout <dur>`
- C 側防呆: 呼叫前比對 `--effort` 允許值(`claude` 錯值 rc=0 照跑)；呼叫後比對 `modelUsage` key 與所選模型，不符即判該呼叫失敗(走失敗處理)。
- 中間產物: repo 外 `/tmp/council/<題目id>/`(§2 temp 規則)，合併寫回後刪；僅記憶摘要進 commit。
- 失敗處理: 單側逾時/額度耗盡/schema 失敗 → 重試 1 次，仍敗則停止接力，以當前稿直接組 final 並填 `degraded`，**禁**剩一側自審、**禁**靜默當雙方共識。
- 長時任務可用 tmux(`cli`)，session 名**禁**撞 `llm-server`/`comfyui`/`pure-llm-guard`。
- script 慣例: 入口 `council.sh`(POSIX sh，守 macOS Bash 3.2 禁忌)，JSON 處理 `python3` stdlib；參照母倉 `skills/` 既有結構。
- 本地 Qwen 日後納入時限制(引自 `MAC/`): 桌面登入 KV 保守檔(`35b` ≤81920、`27b` ≤65536)、Claude Code 直連嚴禁 `auto` 權限模式、`MAX_OUTPUT_TOKENS=8192`。

## 25. 2026-12-10 封存：D11～D14 實作、B1～B4 修正與會審通過結案（15:57～19:33）

- **19:33 會審通過（`77d8056..57764e0`）**：抽 A=`gemini-4-neon-high`/C=`opus/medium`/O=`gpt-6.2-sol/medium`/G=`grok-4.7/medium`(略過)、審 A/C、合 C，`converged` 1 輪 8 呼、0 blocking；清阻塞點、覆寫基準 `57764e0`；suggest 未套用。
- **19:22 B1～B4 修正**：`lib/council.py` 修 `--spec ""` 繞過、`len(got) > 1` 單稿不附首棒查漏、`modelUsage`/`grok result` 型別檢查、`check_merge(got)` 驗 `sources[].from`；`test_council.py` 補 4 項回歸測（53→56）；5/5 測試全過。
- **19:01 首輪會審 FAIL（`77d8056..af63fcc`）**：找出 `lib/council.py` B1～B4 四項 blocking；封存 B0.1～B0.3 入 §24。
- **15:57～16:29 D11～D14 實作**：多方盲抽 ACOG（D11）→ `--spec` 統一代號（D12）→ `n抽m審` 選填、句點分組、別名 `MC`、合組任一側、審組 m≥1（D13）→ `Picker`＋curses `pick` 終端機游標選單（D14）；JSONL v3 18 欄；unittest 46→53、實模型 V14～V16 通過。
