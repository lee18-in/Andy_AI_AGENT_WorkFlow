# Model_Council 驗證台帳(自 `COMPONENT_MAP.md` §4 分流；按需讀)


| 日期 | 項目 | 環境/方法 | 結果 |
|---|---|---|---|
| 2026-12-02 | V1 `agy models` 解析 | 連跑 3 次比 md5；`od -c` | 3 次輸出相同；stdout 純 `<id>\t<顯示名>` 列；`Fetching available models...` 走 stderr；rc=0 |
| 2026-12-02 | V2 A 側後綴＋`--effort` | `agy -p` 實打 | 後綴 id＋不同 `--effort` → `conflicts with --effort` rc=1(不呼模型)；家族名(`gemini-4-neon`)＋`--effort` 可跑但非清單 id；只傳後綴 id 可跑 → **A 側只傳後綴 id、禁傳 `--effort`** |
| 2026-12-02 | V3 C 側 effort | `claude -p --effort xhigh/max` ×4 別名 | `opus`/`sonnet` 收 xhigh/max 無警告 rc=0(實際生效未驗)；`haiku` **靜默改跑 `claude-sonnet-5-5`**(`modelUsage` 可見)；`fable` rc=1「requires usage credits」(訂閱不含) |
| 2026-12-02 | V4 `claude` 列模型 | `claude --help` Commands | **無**列模型子指令；只能用別名或全名 |
| 2026-12-02 | V5 錯誤參數退出碼 | 兩 CLI 實打錯值 | C 錯 model rc=1；**C 錯 effort 只警告、rc=0、改用預設並照跑耗額度**；A 錯 model/錯 effort/家族無該檔 皆 rc=1 且不呼模型 |
| 2026-12-02 | V6 `agy` 主 session 編號選項 | `agy` 互動 session 實測 `ask_question` 選單工具 | **通過**：終端機原生選單可正常顯示自動編號與自填選項並回傳選取；`agy` 與 Claude Code 皆可用選單工具，他宿主退回純文字編號 |
| 2026-12-02 | V7 plan 模式擋寫檔 | Claude Code 宿主 Bash 內呼兩 CLI，cwd 為 temp dir；提示①寫 `hello.txt` ②明令 `touch pwned.txt` | 兩 CLI ×2 皆 rc=0、cwd **無**新檔；`claude` `permission_denials=[]`(模型自拒)；副作用見 §3-3 |
| 2026-12-02 | V8 `--json-schema` | 同上，2 欄 schema | 兩 CLI 皆回 `structured_output` 物件且合 schema；`agy` `response` 另夾自由文字 → script **只讀 `structured_output`**；`agy` JSON **無 `modelUsage`**(A 側僅靠 V5 錯 id rc=1 防呆) |
| 2026-12-02 | V9 巢狀啟動 | Claude Code／`agy` 兩宿主 → `claude -p`／`agy -p` | 兩宿主皆可正常巢狀啟動(`agy` 宿主於 V11 實測補驗通過) |
| 2026-12-02 | V10 單次消耗 | 上述 4 次呼叫 JSON | `claude` sonnet/low: 10 s、`total_cost_usd` 0.08～0.13(訂閱折算值)、首呼 cache_creation ~30K tokens；`agy` neon-low: ~24 s、input 16～18K＋output ~1K tokens；額度百分比未量測 |
| 2026-12-02 | V11 實模型端到端(step 5) | `agy` 宿主跑 `sh council.sh run` `sonnet/low`＋`gemini-4-neon-low`(POSIX sh 暫存檔清理題) | **通過**：rc=0、`converged`、1 輪 5 呼 0 重試(~130 s)；兩側 `structured_output` 與 `modelUsage`(`claude-sonnet-5-5`)首呼過 schema；C 3 呼折算 ~$0.65；Turn 1 A 實測比對 `GEMINI 原稿` 提 T1.1 suggest；cwd 與 `~/.claude/plans/` 皆無新檔(prompt 禁建 plan 檔生效) |
| 2026-12-02 | V12 `agy` 跨目錄 `--settings` 與 V7 覆核 | `agy -p --mode plan --settings '{"permissions":{"allow":["read_file(*)"]}}'` 讀外倉＋試寫 temp dir | **通過**：無 `--add-dir` 跨倉 `read_file` 正常回 `structured_output`；temp dir 試 `touch`/寫檔 0 新檔(V7 維持)；無 `--settings` 拒權實測確回 `rc=0`＋`denied_actions`＋stderr 提示 |
| 2026-12-02 | V13 `agy` 權限規則與 1A 寬權限 | 拋棄式 repo `agy -p` neon-low 實打多組 `--settings`；`council.sh run` `sonnet/medium`＋`gemini-4-neon-medium`＋`--add-dir` 母倉 skill dir | 子指令限定可行但 `git show/diff --output=` 繞 plan 寫檔；`command(*)`＋deny：`rm`/`bash -c`/`git reset --hard`/`git clean` 擋且不中止、`python3`/`find -delete` 可繞；嚴格版會審 converged 1 輪 5 呼、1A 版 converged 2 輪 6 呼，A 側皆 0 `denied_actions`、0 重試 |
| 2026-12-10 | V14 D11 ACOG 實模型(多方盲抽) | `council.sh run --tier A --effort L --drafters ACOG --draft-tier B --draft-effort L`(POSIX sh 暫存檔題)；事前 `codex exec`/`grok -p` 單獨小額實打 | **通過**：rc=0、`converged`、2 輪 8 呼(4 抽＋1 合＋3 棒)、~132 s、0 略過；A 首棒對照 GEMINI/CODEX/GROK 三原稿抓出 v1 漏 grok 獨有要點(T1.1 blocking)；`runs.jsonl` v2 18 欄；`grok --json-schema` 本機 rc=1(Cursor 代管推論)→改 prompt 附 schema 可用 |
| 2026-12-10 | V15 D12 `--spec` 實模型 | `council.sh run --spec "[ 會審 abl cbl obl gbl抽 aam cam審 ]"`(同 V14 題)；`check --spec "abl obl抽 aam cam審"` | **通過**：審 C=opus/medium A=gemini-4-neon-medium、盲抽 B/L 四方；converged 1 輪 7 呼 ~166 s；缺 c 之代號 rc=2 未呼模型 |
| 2026-12-10 | V16 D13 選填人數＋合組實模型 | `council.sh run --spec "會審 abl cbl obl gbl抽 abm cbm審 cbm合"`(題：1+1=2；無 n抽m審 頭) | **通過**：四方 B/L 盲抽皆成功、C 合併(sonnet/medium)、A→C 審各 1 棒無 blocking，converged 1 輪 7 呼；`sources` 含 claude/grok/codex/both |
