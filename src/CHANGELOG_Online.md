# CHANGELOG — AI_AGENT_Playbook_Online（版本紀錄）

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.


> 供分支C版本升級判定使用：每次對六份模板的規則有實質新增/修改時才 +1，純文字潤飾不算版本異動。

* **v1**（2026-07-06）：初版版本化。內容包含：AGENTS.md（§0 強制第一步、交接日誌書寫規範、§1 階段分工、§2 交接協定、§2.1 Review Loop、§3 Commit 格式、§4 邊界含 Git Hook 說明、§5 技術脈絡）、LLM_MEMORY.md、CLAUDE.md/GEMINI.md、README 頂端注入、Git Hook（模板6：pre-commit + commit-msg）、分支A/B/C 三種導入流程。
  * ⚠️ 位置註記：v1 以及版本化之前的舊版（AGENTS.md 無 `Playbook-Version` 標記者），專案技術脈絡（建置指令、測試指令、程式碼慣例）寫在 **AGENTS.md §5**；自 v2 起搬至 LLM_MEMORY.md〈E. 專案技術脈絡〉。這些舊專案升級/導入時，必須依 B-Step 2 把舊 §5 已填的值搬遷過去，不得丟失。
* **v2**（2026-07-06）：AGENTS.md 憲法純化——移除 §5 的依專案填寫欄位，改為固定指向文（技術脈絡一律看 LLM_MEMORY.md）；模板2 LLM_MEMORY.md 新增〈E. 專案技術脈絡〉承接建置指令、測試指令、程式碼慣例，由 agent 隨專案實況更新。自此 AGENTS.md 覆蓋制零例外（B-Step 2 / C-Step 3 不再有「§5 沿用舊值」），每個專案的 AGENTS.md 條文完全相同；導入/升級時舊 AGENTS.md §5 已填值搬遷至 LLM_MEMORY E 區。分支A/B 步驟同步調整（A-Step 1 不再填 §5、A-Step 3 與 B-Step 4 增加 E 區填寫）。
> ⚠️ **v3 / v4 編號說明（2026-08-10 合併時補記）**：v3 與 v4 是**兩台機器在同一時期各自平行開發**的產物，兩邊當時都自稱「v3」。合併時依先後與設計優劣重新編號：08-09 那批為 v3，08-10 那批為 v4，合成結果為 v5。**任何專案都沒有真正安裝過 v3 或 v4**（兩者都未推廣即被 v5 取代），分支 C 升級時把 v2 之後視為「一次跳到 v5」即可，不必逐版套用。

* **v3**（2026-08-09）：三項修正。
  1. **模板2 A 區「最新 commit」欄改為「交接基準 commit」**，語意由「我做到哪」變更為「我接手時專案停在哪」，接手時填入、工作期間不再更動。原欄位要求把本次 commit 的雜湊寫進記憶檔，但雜湊由檔案內容算出，寫進去就會改變雜湊，屬自我指涉、數學上無解（`--amend` 實測無效），導致該欄永遠落後一筆，並誘使下一個 agent 為「補正」而重複交接同一段工作。AGENTS.md §2 新增此欄的填寫時機、禁止自我指涉的明文，以及 hash 因 rebase/amend 失效時改用 `git log --oneline -10` 的退路。**副作用是審閱能力增強**：§2.1 Review Loop 的審閱指令改為 `git diff <交接基準 commit>..HEAD`，可涵蓋上一手做的每一筆 commit，不再因只看 `git show HEAD` 而漏掉前面幾筆。B-Step 4 / C-Step 3 新增舊欄位遷移指示（既有 LLM_MEMORY.md 的唯一改寫例外）。
  2. **AGENTS.md §4 新增「作用範圍僅限本檔所在目錄」**：巢狀導入（monorepo 子專案，或上層已有另一套工作流）時一律以本目錄該套為準，規則衝突以本檔為準，禁止修改上層的 `AGENTS.md` / `LLM_MEMORY.md`，禁止把本目錄交接日誌寫到上層那份；需動到本目錄以外的檔案時先回報使用者。Step 1 新增上層目錄偵測與回報，並載明分支判定只看指定目錄自己。
  3. **模板6 `pre-commit` 改為自動判定管轄記憶檔**：舊版寫死 `grep -q '^LLM_MEMORY\.md$'`，只認 repo 根目錄那份，導致工作流裝在子目錄的專案（monorepo）每一筆 commit 都被擋下。新版改為「對每個異動檔案往上找最近的一份 `LLM_MEMORY.md`」，多層工作流各自獨立、互不干擾，且不屬任何工作流的目錄直接放行。腳本不需依專案修改，原文安裝即可。**升級時務必整份覆蓋舊 `pre-commit`。**
* **v4**（2026-08-10，平行分支）：回寫本地版（LOCAL 變體）已修的通用缺陷 ＋ 修 `commit-msg` 致命 bug。此分支對「commit 自我指涉」與「pre-commit 管轄判定」也各有一套解法，但在 v5 合併時判定 v3 的解法較優而未採用（見 v5）。以下為**存活至 v5** 的內容：
  * **致命 bug 修正**：`commit-msg` 加白名單放行 `Merge` / `Revert` / `fixup!` / `squash!` 開頭的訊息，修正原本連分支合併、還原、壓縮提交都會被 §4「禁止 `--no-verify`」鎖死、完全無法 commit 的問題。
  * **回寫本地版已修的缺陷**：Review Loop 新增使用者豁免逃生口（§2.1）；防膨脹維護解除 `[plan]` 階段綁定（§0）；交接日誌時間戳規範改為強制以系統指令取得、插入前掃全份確認時序（§0）；README 插入註解新增 YAML front matter 例外處理（A-Step 4 / B-Step 5）；Step 1 補灰色地帶問答與「有 LLM_MEMORY 無 AGENTS」（前次導入中斷）情境的判定；A-Step 2 補 `@` import 的實際跨工具支援範圍註記。
  * **被覆蓋的舊自訂規則改用 git 原生機制存檔**，而非照搬本地版的獨立檔案設計：本地版沒有版控保底才需要 `_handover/OVERRIDDEN_RULES.md`；Online 版本來就有 git 歷史。B-Step 2 改為確認覆蓋前的 `AGENTS.md` 已 commit 過、交接日誌摘錄規則重點並記下 hash（取法為 `git log -1 --format='%h' -- AGENTS.md`），用 `git show <hash>:AGENTS.md` 找回。C-Step 3 同步補上此要求，並改為「細節一律以 B-Step 2 為準」避免重述時漏繼承。
  * **補記合併情境的真實邊界**：模板 6 安裝說明載明「git 對自動產生的合併 commit 只跑 `commit-msg`、不跑 `pre-commit`，fast-forward 兩支都不跑」，並明確否定「每次 commit 都碰 `LLM_MEMORY.md` ⇒ 任何兩條分支必然在該檔有差異」這個不成立的推論（實測：兩條分支改同檔不同區段會乾淨自動合併、不衝突）。
* **v5**（2026-08-10）：合併上述兩條平行分支，並修掉兩邊審閱各自抓到的同一個致命 bug。
  * **致命 bug：非 ASCII 檔名讓 `pre-commit` 失效**。兩台機器**各自獨立**審出同一問題、也得出同一修法，交叉驗證成立。`git diff --cached --name-only` 在 `core.quotePath`（預設 true）下會把含非 ASCII 位元組的路徑輸出成 C 風格引號字串（如 `"sub/\346\270\254\350\251\246.md"`），前導的 `"` 使 `${f%/*}` 取到錯誤目錄名，往上找不到記憶檔，於是**誤判成上層管轄**（上層有記憶檔時）或**靜默放行**（上層沒有時），後者等同 §0 的強制要求被繞過且無任何錯誤訊息。修法：改用 `git -c core.quotePath=false diff --cached --name-only --diff-filter=ACMRD`。**本 Playbook 的目標使用者多為中文筆記庫，中文檔名是常態而非邊角案例。**
  * **已知限制據實補上**：`core.quotePath=false` 仍不涵蓋檔名含 `"` 或 `\` 的情況（git 照樣輸出引號跳脫形式），連同原本就有的「檔名含換行」一併寫進腳本註解，不假裝已完整支援。
  * ⚠️ **v5 未修的已知風險已於 v6 處理完畢**，v5 不應對外導入，請直接使用 v6。
  * **設計取捨（兩案擇一的結果）**：v3 的「自動判定管轄記憶檔」勝過 v4 的「`PLAYBOOK_ROOT` 人工設定路徑」——自動判定沒有設定項，**在架構上直接消滅了設定寫錯（尾斜線、開頭 `./`）造成整支 hook 無聲失效、以及路徑含正則 metachar 造成誤判這兩類缺陷**，且原生支援多層巢狀。同理，v3 的「交接基準 commit」勝過 v4 的「上一筆 commit」——前者固定不動，使 `git diff <基準>..HEAD` 能涵蓋上一手的每一筆 commit，後者只能涵蓋最後一筆。A-Step 5 / B-Step 6 / 模板 6 安裝說明中所有 `PLAYBOOK_ROOT` 設定指示一併移除，改為「原文安裝即可，不需依專案修改」。

* **v6**（2026-08-11）：修掉 v5 審閱（不通過）列出的 6 項缺陷。**升級時務必整份覆蓋舊 `pre-commit`，並補上 `.gitattributes`。**
  1. **【阻擋】管轄錨點收斂，消滅「任何一份同名檔案都算數」與隨之而來的死鎖**：v5 的 `pre-commit` 只要看到 `LLM_MEMORY.md` 就當管轄錨點，範例／測試資料夾裡的一份樣本記憶檔會憑空對該目錄下所有 commit 多出要求；**若那份檔案又被 `.gitignore` 忽略，`git add` 直接拒絕、§4 又禁 `--no-verify`，該目錄底下就永久無法 commit**（已實測重現）。v6 改為「工作流根目錄 ＝ 同時存在 `AGENTS.md` 與 `LLM_MEMORY.md`」，Playbook 導入時兩檔必定成對，用成對當條件不會漏判真正的工作流，卻直接消滅整個誤判類別。另補一道保險：真的遇到「管轄記憶檔被忽略且未納入版控」時，改印可操作的錯誤訊息（教使用者移出 `.gitignore`，或移除範例目錄的 `AGENTS.md`），不再留下一個無解死鎖。A-Step 5 / B-Step 6 同步加註導入前的 `.gitignore` 檢查。
  2. **【阻擋】§2 與 §2.1 的「第一件事」互相抵銷，Review Loop 被自己的憲法廢掉**：§2 要求接手第一件事就把 HEAD 覆蓋進〈交接基準 commit〉，§2.1 要求接手第一件事是用 `git diff <交接基準 commit>..HEAD` 審上一手。照 §2 字面先覆蓋，該欄即等於 HEAD，§2.1 的 diff 恆為空——審閱所需的起點被自己抹掉。v6 在 §2 明訂 **「先審，後覆蓋」**，§2.1 同步加註「此處用的是前一手留下的舊值」。
  3. **CRLF 換行導致 hook 在 Linux 全面失效**：這兩支是 POSIX sh 腳本，以 CRLF 存進版控時 shebang 變成 `#!/bin/sh\r`，**Debian／Ubuntu 系（`/bin/sh` 是 dash）直接 `exit 2`，每一筆 commit 都掛掉**且訊息與本機制毫無關聯（已實測）；Git Bash 的 `sh`／`bash` 容忍 `\r`，所以在 Windows 上測不出來。模板 6 安裝說明與 A-Step 5 / B-Step 6 新增**必做**項目：`.gitattributes` 加一行 `scripts/hooks/* text eol=lf`。
  4. **§2 指令與要求不符**：條文要求把雜湊「連同訊息」寫入，但給的指令是 `git rev-parse --short HEAD`（只吐雜湊）。改為與其餘四處一致的 `git log -1 --format='%h %s'`。
  5. **大量檔案 commit 的效能**：v5 是每個異動檔案各自往上逐層 `stat`，實測 2000 檔的 commit 在 Windows 上耗時約 15 秒（無截斷、判定正確，純粹是延遲）。v6 先把異動檔案收斂成不重複的目錄清單再往上找，成本由 O(檔案數×深度) 降為 O(不重複目錄數×深度)。
  6. **§0 的 `./LLM_MEMORY.md` 歧義**：`./` 依 agent 當下的工作目錄解析，巢狀導入時（工作目錄在 repo 根、讀的卻是 `sub/AGENTS.md`）會指到上層那份，正好違反 §4「作用範圍僅限本檔所在目錄」。§0 與 §5 改為「本檔所在目錄的 `LLM_MEMORY.md`」——認檔案位置，不認工作目錄。
  * 另補：腳本註解新增「判定讀的是工作樹」的行為說明——本次 commit 若刪掉某層的 `AGENTS.md` 或 `LLM_MEMORY.md`，該層即不再是工作流根目錄，其下異動改由上一層管轄。這是刻意行為，不是 bug。

* **v7**（2026-08-11）：修掉 v6 審閱列出的缺陷，並補上變體標記。**升級時 `AGENTS.md` 需整份覆蓋（新增了 `Playbook-Variant` 標記行）。**
  1. **新增 `<!-- Playbook-Variant: online -->` 標記，解決「導入後的專案無法自我表明屬哪個變體」**：本 Playbook 有 online／local 兩個變體，交接機制整套不同（online＝commit／`git diff`／Git Hook，local＝`_handover/` 快照資料夾），但過去導入後的 `AGENTS.md` 只帶版本號、不帶變體，**拿錯 Playbook 跑分支 C 會把目標專案的機制換成不相容的另一套**。標記加在模板 1 第二行，C-Step 1 新增「先比對變體，再比對版本」——變體不符立即停手回報，沒有標記時不准用猜的、要看 §2 交接機制判定並請使用者確認。同時明文禁止跨變體比較版本號大小（兩份各自維護獨立序列，`local v2` 與 `online v7` 無可比性）。A-Step 1／B-Step 2 的「保留標記」指示同步改為保留**兩行**。
  2. **修正文首版本號與模板標記不一致**：v6 升版時漏改文首，文首寫 `v5` 但模板 1 標記已是 `Playbook-Version: 6`。C-Step 1 正是拿文首當「本檔目前版本」比對，不一致會讓升級判定錯亂。文首同時補上變體標示。
  3. **模板 6 `pre-commit`〈已知限制〉補上「配對缺失則靜默放行」**：v6 把管轄錨點收斂為「`AGENTS.md` 與 `LLM_MEMORY.md` 成對」，代價是**只有 `LLM_MEMORY.md` 而缺 `AGENTS.md` 的目錄完全不受約束、且無任何警告**（匯入中斷或 `AGENTS.md` 被移除時會遇到）。行為本身刻意保留（漏擋未完成導入的目錄，代價低於讓範例資料夾卡死所有 commit），但 v6 的〈已知限制〉清單沒寫這一條，與該清單自稱「不要誤以為已涵蓋」的用途不符。已補上，並註明排查方向：某目錄該受管卻沒被要求記憶檔時，先檢查該層 `AGENTS.md` 是否存在。
  4. **C-Step 3 補上 `.gitattributes`**：v6 把「`.gitattributes` 加 `scripts/hooks/* text eol=lf`」列為必做，但只寫在 A-Step 5／B-Step 6，**分支 C（既有專案升級）實際會讀的 C-Step 3 完全沒提**，該處只重述 v3 時代「務必整份覆蓋 `pre-commit`」的舊理由。`.gitattributes` 是模板 6 以外的獨立檔案，覆蓋腳本不會順帶做到，漏掉的專案一旦有人在 Linux clone 就會每筆 commit 都掛掉。
  * **新增回歸測試套件 `tests/run_hook_tests.sh`**（本開發專案內，不隨 Playbook 匯出）：直接從本檔模板 6 圍籬抽出兩支腳本實跑 36 項情境，涵蓋歷來每一個真實缺陷（R1 非 ASCII、V1 錨點與死鎖、V5 效能結構、V7 工作樹判定、`commit-msg` 白名單等）。此前每輪審閱的驗證都是臨時沙箱、測完即刪，下一手無從複驗只能重新發明標準，導致 v3～v6 連續四輪都「找到新缺陷」卻無法收斂；固化成套件後只會累加不會遺失。

* **v8**（2026-08-11）：模板 1 AGENTS.md 新增語言與編碼硬性規範——本專案所有系統文件、代碼註解、記憶檔（`LLM_MEMORY.md`）與交接日誌，預設統一採用 UTF-8 編碼與繁體中文（Traditional Chinese）。升級時 `AGENTS.md` 需整份覆蓋。

* **v9**（2026-08-11）：模板 1 (`AGENTS.md`)、模板 2 (`LLM_MEMORY.md`) 與模板 5 (`README.md`) 的預設產出內容檔頭統一加上 `> - **Language and Encoding Standards**: All system files, code annotations, memory files (LLM_MEMORY.md), and handover logs for this project are uniformly encoded in UTF-8 and Traditional Chinese by default.` 標記；並於指令中要求建立 `ARCHIVE.md` 時檔頭亦比照放置，解決 Cursor 等編輯器讀檔時重複編碼偵測的問題。

* **v10**（2026-09-03）：引入三層架構（按衰減速度切分為不變的規則層 `AGENTS.md`、隨時間衰減的狀態/日誌層 `LLM_MEMORY.md`、以及長期不衰減的知識庫層 `COMPONENT_MAP.md`）；防膨脹門檻由筆數門檻改為位元組門檻（10KB）；交接日誌規範單筆長度上限約 1200 bytes；Review Loop 排除純粹更新 `COMPONENT_MAP.md` 的情況；專案技術脈絡（建置/測試指令、慣例）移至 `COMPONENT_MAP.md` 記載。

* **v11**（2026-10-22）：解決「宣告未驗證（Declared-but-Unverified）」與「待審堆積」兩大結構性問題，並對齊模板 2 與 A/B/C 步驟至三層架構。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **§0 接手環境自檢（D29）**：規定每次接手時執行 `git config --get core.hooksPath`；若為空值則立即執行 `git config core.hooksPath scripts/hooks` 與 `chmod +x scripts/hooks/*` 啟用，並在當次交接日誌〈地雷警告〉記一筆（若已為 Cursor Cloud Agent 的 `agent-hooks` 則不覆寫）。消滅 `git clone` 後因 `.git/config` 不隨版控同步導致 Git Hook 長期靜默空轉的盲點。
  2. **§0 交接日誌必填〈驗證方式〉與長期地雷分流（D30）**：交接日誌結構新增必填欄 `驗證方式:`（未驗證須明寫「未驗證」；凡宣告某機制或 `.gitignore` 規則已啟用，須附實際指令輸出如 `git check-ignore -v`）；長期有效的環境地雷規定一律分流寫入 `COMPONENT_MAP.md`。
  3. **§0 待審下壓保護**：追加新條目前，若原最上方條目含未結案之「需要審閱」，必須先將該待審項目（含基準 commit 範圍）抄入 A 區〈阻塞點〉，始得插入新條目，防止待審被後續條目掩蓋後直接封存。
  4. **§2.1 雙軌結案（使用者簽結）、批次審閱與軟性提醒**：增列「使用者簽結（事後審結）」為正式結案管道——使用者檢視後明示「這筆我看過，結案」（或同義語），agent 於日誌記錄時間與「使用者已審閱結案」並自阻塞點移除，效力等同新 session 審閱通過；明文規定單一新對話可一次批次審結多筆待審；未結案待審達 2 筆以上時，接手開頭主動軟性提醒（不硬擋提交）；免審清單擴充納入 `ARCHIVE.md`。
  5. **模板 2 與 A/B/C 步驟對齊 `COMPONENT_MAP.md` 及文字整理**：移除模板 2 殘留的舊〈E. 專案技術脈絡〉，將 A-Step 1/3、B-Step 2/3/4、C-Step 3 的技術脈絡指向統一對齊 `COMPONENT_MAP.md`；保留檔頭英文編碼標記防 Cursor 重複偵測，刪除 §4 重複中文語言條文並統一全形標點。
  6. **測試套件補強（D32）**：`tests/run_hook_tests.sh` 新增第 12 節「前提缺失偵測與接手自檢」對照測試。

* **v12**（2026-10-28）：修補 §0 與 §2.1 邊界死角、新增 §6〈對人訂正〉，並精簡全文贅字。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **§0 路徑、空殼建立與詞彙對齊**：防膨脹搬遷路徑 `./ARCHIVE.md` 改為「本檔所在目錄的 `ARCHIVE.md`」（消除巢狀導入時的 `./` 工作目錄歧義）；明訂 `COMPONENT_MAP.md` 開頭須有〈六十秒進入狀況〉（缺則補上），且不存在時改為「先確認本檔所在目錄真的沒有，再建立含〈六十秒進入狀況〉的空殼，然後讀」（消除「必先讀」與「要記錄時才建」的啟動矛盾）；模板 1 與模板 2 的「同一工作階段」統一改為「同一輪接手」（保留「換階段」指 §1，避免兩個「階段」混讀）。
  2. **§0 接手環境自檢與待審下壓邊界補強**：明文規定 `core.hooksPath` 若已為其他非空值，不要改成 `scripts/hooks`；`chmod` 失敗不中斷接手，皆不必每輪問使用者。且環境自檢或保存現場的〈地雷警告〉若獨立成新條目，視同追加，須先走〈待審下壓保護〉。
  3. **§0 與 §2.1「為什麼」範圍劃界與軟性提醒寫死**：劃清「為什麼這樣決定」進 `COMPONENT_MAP.md`、交接日誌「完成了什麼」的「為何改」只留一行；於 §2.1 寫死「未結案達 2 筆時，軟性提醒是多問一句，不免除審閱；『不硬擋』管的是提交，不管跳過審閱去開工」。
  4. **新增 §6〈對人訂正〉（獨立於 §4 邊界）**：只限本輪對話裡剛做的回答——人類使用者指證有錯誤，且判斷確實有錯、無異議時，簡短承認後直接修正並繼續，禁止再花 token 與時間解釋上一次為什麼做錯；已交接的 commit、已定案計畫仍走 §1 與 §2.1。
  5. **全文去贅字**：在不改語意、邏輯、架構下刪減贅字贅詞，縮短每次讀取憲法的上下文成本。

* **v13**（2026-11-18）：新增 `COMPONENT_MAP.md` 16 KB 三向分流、§2 Git 同步衝突防呆、§0 環境自檢防空設、§2.1 收斂 3 檔免審與人類決議詳述規範、導入清單補齊，並以純英文術語＋條文解析度優化精簡全文。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **§0 單一接手順序、`COMPONENT_MAP.md` 寫入紀律與 16 KB 三向分流**：將 §0／§2／§2.1「第一件事」收斂為單一明確順序（讀三檔 → 環境自檢 → 髒樹先保存 → 有待審先審閱 → 覆蓋 `交接基準 commit` → 開工）；`COMPONENT_MAP.md` 嚴禁寫入未驗證猜想與未定案討論，超過 16 KB 時分流（失效歷史進 `ARCHIVE.md`、有效明細外移按需子檔如 `docs/`、主檔必留核心紅線與指路）。
  2. **§0 環境自檢防空設**：先確認 repo 根目錄存在 `scripts/hooks/`（含 `pre-commit`／`commit-msg`）再設 `core.hooksPath`，缺目錄或腳本則保留空值勿強設無效路徑，改於〈地雷警告〉註記未裝 hook（並補齊 `tests/run_hook_tests.sh` 第 12 節對照測項）。
  3. **§2 Git 同步衝突防呆**：明訂禁對含雙方異動檔案用 `--ours`／`--theirs` 機械覆蓋（尤以 `> 3` 檔或單檔 `> 3` `conflict hunk`／語意交錯）；優先讀 `Git index`（`:1:/:2:/:3:`）或系統 `temp dir` 合完即刪、禁留 `working tree`；規範 `LLM_MEMORY.md`／`COMPONENT_MAP.md` 合併與 `merge`／`rebase` 退路，涉業務二選一或 `AGENTS.md` 衝突停手問使用者。
  4. **§2.1 收斂 3 檔免審與審查決議呈現規範**：移出 `COMPONENT_MAP.md`，僅純更新 `LLM_MEMORY.md`／`README.md`／`ARCHIVE.md` 免寫「需要審閱」；審查模式需人類決議時，回覆須詳述待決內容、建議參考選項與各選項優缺點分析（日誌仍守 1200 `bytes`）。
  5. **導入步驟、模板補齊與術語純英文化**：`Step 1`、`B-Step 1` 盤點補列 `COMPONENT_MAP.md`；模板 1 存檔聲明去舊 monorepo 名稱（保留 `⚠️ 本檔為模板` 相容測試）；模板 2 修「總結封存」錯字與術語；模板 5 HTML 註解補 `COMPONENT_MAP.md`；全憲法技術術語純英文化並精簡贅字（Online 體積減約 18.7%）。

* **v14**（2026-11-24）：全域人類決議極簡編號化、純唯讀問答免自檢交接、時間戳改優先用系統 `metadata` 與按需重讀記憶檔、`§2.1` 明訂 `/clear` 視同 `new session` 且禁派 `subagent` 代審、清表併原 §5 與原地濃縮 §2 衝突防呆。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **§5〈對人決議與訂正〉（全域人類決議極簡編號化＋原 §6 單行化遞補）**：將原 §2.1 人類決議規範升為全域適用，要求逐條編號（`1.` `2.`…）且選項編號（`1A` `1B`…），僅簡述待決點、建議方向與極簡優缺點，待使用者拍板或點名編號再展開細節；原 §6〈對人訂正〉壓為單行併入。
  2. **§0 純唯讀免自檢與免交接、省工具呼叫與併原 §5**：純唯讀問答且不改檔時，讀畢三檔即可回答，免跑環境自檢、免覆蓋交接基準與免寫日誌（涉及改檔、§2.1 審閱或開工才走完整接手順序）；時間戳優先取自本輪系統 `metadata`（須含本機時分，否則用指令；禁推算）；改為多 agent 併發、拉取遠端或 `edit` 匹配失敗時才先重讀 `LLM_MEMORY.md`；清掉〈三檔分工〉Markdown 表格並併入原 §5〈專案技術脈絡〉（保留「（隨實況更新）」與「缺則補」）。
  3. **§2 與 §2.1 精簡防洞**：§2〈同步衝突〉原地濃縮並維持三子列點（守住單檔整份覆蓋自足，零紅線遺失）；§2.1 合併正反重複之 3 檔免審條文，明訂 `/clear` 完全清空 `context`（非 `/compact`）重讀三檔獨立起手視同 `new session`，並全面禁止派 `subagent` 代審剛交異動（守住 D8）。
  4. **§4 與模板 2 同步對齊**：精簡 §4 Hook 敘述；模板 2 註解同步對齊按需重讀、`metadata` 時間戳與檔尾引用（改為 `見 AGENTS.md §0`）；五檔頂端英文 UTF-8／繁中編碼聲明維持不刪。

* **v15**（2026-11-24）：Monorepo 巢狀限 dir、排程/CI Bot 純 data file 邊界、`LLM_MEMORY.md` 整檔 16 KB 防膨脹、Build Micro-Loop、`B-Step 4` 掃描對照表、多 LLM 生態分化＋轉接頭紅線、全文電報體精省＋單 token 原詞＋去裝飾標記，及模板 2 去重複註解與短標題。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **Monorepo 巢狀限 dir（§2/§2.1）**：§2 `[takeover]` 限**僅就本 dir 未提交變更**保存（跨 dir 髒檔/untracked file 禁越界納入，改記〈地雷警告〉逐檔 `git add`）；§2.1 review 改 `git diff <交接基準 commit>..HEAD -- <本 dir>`（repo 根可省 path）。
  2. **排程／CI Bot 純 data file 邊界（§4，不動模板 6 Hook）**：§4 末條明訂僅排程／CI Bot 純更新專案已宣告產出 data file（如 `public/health.json`）免改 `LLM_MEMORY.md`（禁混改 code/config，agent 禁自豁免）；`scripts/hooks/pre-commit` 不動，守住 D7 零後門。
  3. **`LLM_MEMORY.md` 整檔 16 KB 防膨脹＋母本 `scripts/check_hooks.sh`（§0）**：§0〈防膨脹維護〉增 `LLM_MEMORY.md` 整檔 `> 16 KB` 清 A 區已解除舊紀錄、外移/封存過期 B 區至 `ARCHIVE.md` 或按需子檔並去重（禁刪未結待審與紅線）；母本新增跨倉 `core.hooksPath` 健檢工具 `scripts/check_hooks.sh`（不進模板 6，預設唯讀、`--fix` 僅修空值倉不覆寫他值）。
  4. **Build Micro-Loop（§1 `[build]`）**：明訂「小步實作（有 build/test 指令每步改完即驗，禁堆大段未驗變更）」，純筆記倉無指令則零干擾。
  5. **Playbook `B-Step 4` 掃描對照表與多 LLM 生態分化（`A-Step 2`/`B-Step 3`/`B-Step 4`/§4）**：`B-Step 4` 補 6 列常見專案偵測與 build/test 指令速查表（純筆記填「無」，須讀檔或實測確認）；§4 補工具入口轉接頭禁覆寫/放寬憲法紅線，`A-Step 2`/`B-Step 3` 補 Codex/Antigravity/Claude Code/Gemini CLI/Cursor 與本地小視窗外掛分化指引（守 D12/D13 各倉 `AGENTS.md` 一致）。
  6. **全文電報體精省＋單 token 原詞＋模板 2 去重複註解**：§0〈三檔分工〉明訂精省原則（去贅字、助詞、空泛動詞與純語法量詞；單 token 常見原詞直寫原文；禁省物理單位、否定強制字、量化門檻與契約錨點），全文去多餘反引號與過密粗體（含 8 項新規後僅 `10,219 B`）；模板 2 刪 20+ 行重複教學註解改留 1 行格式索引，日誌標題省 `使用工具:` 改 `### YYYY-MM-DD HH:MM [階段] <工具>`。

* **v16**（2026-11-26）：新增 `ARCHIVE.md` 16 KB 防膨脹與檔頭索引機制，並採分層語系將 `AGENTS.md` 改為精簡電報體英文。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **`ARCHIVE.md > 16 KB` 獨立防膨脹與檔頭 `## 0. 索引總表`（§0/`B-Step 4`/`C-Step 3`）**：§0〈Anti-Bloat Maintenance〉獨立增 `ARCHIVE.md > 16 KB` 條文——禁主 context 整檔載入；檔頭維 `## 0. 索引總表`（`日期｜#標籤｜錨點｜摘要`，禁死行號，凡自 `LLM_MEMORY.md`/`COMPONENT_MAP.md` 等任一來源搬入皆於表頂補 1 行）；先讀檔頭索引再局部讀，缺漏時派輕量唯讀 subagent 回傳摘要＋行號（無 subagent 則搜尋定位）。`B-Step 4`/`C-Step 3` 補 4 欄規範、檔頭位置（英文編碼聲明與 `[!NOTE]` 之後）及既有大檔唯讀小模型一次性補建防呆（`git diff -- ARCHIVE.md` 驗刪 0 行）；零新腳本、零新檔、不動 §2.1 三檔免審白名單。
  2. **分層語系 `1B`：`AGENTS.md` 全文改精簡電報體英文（模板 1）**：僅 `AGENTS.md` 改精簡電報體英文以強化 `MUST`/`NEVER` 強制指令遵從度與英文規則精度（`12,405 B`/93 行）；檔頭保留 `Language and Encoding Standards` 前綴並分層鎖定全專案 UTF-8、對人回覆繁中、記憶檔/`README.md`/code 註解/log 維持「電報體繁中＋高頻/單 token 原詞」（防飄純英）；鎖死全數既有繁中欄位、章節、觸發錨點與 §3 繁中 commit 範例，§4 改 `this file's dir prevails`；模板 2～6 維持不動。

* **v17**（2026-11-27）：§5 消滅「零改動」假優點與「改 code/script」假缺點，並於 §1 `[build]` 補強 PDCA Act 閉環。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **§5〈Human Decisions & Corrections〉禁止假優缺點（雙版同句）**：純缺陷無真實取捨時直陳修法，禁將「零改動／不改檔（zero change）」列為優點、禁將「寫／改 code 或 script」算作缺點；唯有真實架構／業務取捨或增加每輪必讀常駐檔案的 context/token 成本才列缺點，同時保留 `ultra-short` 精簡限制。
  2. **§1 `[build]` PDCA Act 閉環補強**：維持三階段不動 `commit-msg` hook；驗證失敗須追根因並將重複踩坑固化入專案自身 test／script 與 `COMPONENT_MAP.md`（禁私改 `scripts/hooks/*`）；一般受阻仍記 log 並停手該項，若屬設計／前提錯誤則於 log 提議退回 `[plan]` 交使用者裁定（守 §1 僅使用者切換階段）。

* **v18**（2026-11-27）：明訂對人回覆採自然白話繁中、結論先行並節省 output token，不套用記憶檔／日誌電報體。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **§0 Telegraphic Principle 邊界澄清**：明訂 file／log 電報體不適用對人回覆，指向 §5。
  2. **§5 新增 Plain Replies 並微調 Human Decisions**：規範對人回覆以自然繁中完整白話句精簡 output token、結論先行並說明必要影響與下一步，刪重複與贅詞但保留背景／因果，術語與內部編號僅於有助決策／操作／查證時提供；Human Decisions 之 `ultra-short real pros/cons` 改為 `brief, plain-language real pros/cons`（保留編號、真實取捨與純缺陷直陳修法規則）。

* **v19**（2026-11-27）：純 Branch C 憲法同步免寫 `LLM_MEMORY.md` 與免逐倉重審，根除閒置倉記憶檔遭升版日誌洗版膨脹。**升級時 `AGENTS.md` 與模板 6 `scripts/hooks/pre-commit` 需一併覆蓋。**
  1. **§2.1／§4 狹義豁免（D45）**：自最新 Playbook 純同步覆蓋 `AGENTS.md`（及單行 `CLAUDE.md`/`GEMINI.md` 轉接頭）免寫 `LLM_MEMORY.md`、免下壓待審與免逐倉重審（版本歷程由 `git log -- AGENTS.md` 留存；手改 `AGENTS.md` 或混改任何其他檔案仍須依規則寫日誌並送審）。
  2. **模板 6 `scripts/hooks/pre-commit` 同步放行純憲法同步**：當工作流根目錄（成對存在 `AGENTS.md`＋`LLM_MEMORY.md`）本次 staged 檔案僅含該層 `AGENTS.md`/`CLAUDE.md`/`GEMINI.md` 時免驗該層 `LLM_MEMORY.md`；混改任何其他檔案、非工作流目錄或拆除 `AGENTS.md` 仍維持硬擋（補 `tests/run_hook_tests.sh` 第 13 節 7 項回歸測試；並將比對抽為 `is_exempt_const_file()` 避開 macOS `/bin/sh` Bash 3.2.57 `$(...)` 內 `case` 語法錯）。

* **v20**（2026-12-02）：user 觸發之跨模型會審可兼作 §2.1 審閱，省另開獨立 session 摩擦，同時維持跨模型與獨立 context 隔離紅線。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **§2.1 新增 `Council Review`（D47，源 `Model_Council` D2）**：`agent-council`（`[會審]`）於 ≥2 家廠商模型、每棒新起唯讀程序（禁 `--continue`/`--resume`）、brief＝三檔＋`git diff <交接基準 commit>..HEAD` 時，可取代 new-session 審閱，寫 code 之 session 亦可於 commit 後經 user 觸發自啟；主 session 只轉交 brief 並照抄 `final.md` 結論，禁改判、禁重跑撈 Pass：`converged` 且 0 未解 `blocking`＝Pass、`unresolved`＝Fail（禁自修，停手待裁）、`degraded`（單側）不算數改走 new session。
  2. **`No Self-Review` 加例外括號**：「禁派 subagent 代審」唯一例外＝上述 Council Review。
  3. **單一真相源（不違 D40）**：判準只寫憲法 §2.1；`agent-council` `SKILL.md` 只引本條、不重抄。LOCAL 版無 `git diff` 可作 brief，維持 v13 不動。

* **v21**（2026-12-09）：§5 `Plain Replies` 補預設篇幅上限，並於 §4 明訂快速修憲授權門檻（D51）。**升級時 `AGENTS.md` 需整份覆蓋。**
  1. **§5 `Plain Replies` 增設預設上限（雙版同句）**：明訂預設 `<=10 short lines`（結論、具體影響、下一步先行），除非為操作／決策所必需或使用者追問展開，否則略去檔名路徑、commit hash 與測試／指令明細。
  2. **§4 快速修憲授權門檻（雙版同原則）**：小幅度安全修憲若欲略過提案／草案流程，須先呈現精確修改字句並取得使用者明確回覆 `同意快速修憲` 後始得改檔與同步。

* **v22**（2026-12-18）：分層記憶（聯邦制 L0～L4＋職人層）＋`Script-First`＋解綁單檔自足。**升級非純憲法同步：須先於 `[plan]` 完成記憶遷移 ①～④ 與確認，最後才覆蓋 `AGENTS.md`。**
  1. **§0 `Script-First`**：重複任務／test 優先 script／CLI；限 §1 權限內，不取代 §2.1 審閱。
  2. **§0 `Three-File Division` → `Layered Memory (Federal Model)`**：L0 `AGENTS.md`／L1〈六十秒〉＋〈專案根本法〉／L2〈專案環境〉＋`docs/`／L3 `LLM_MEMORY.md`／L4 `ARCHIVE.md`／Crafts；`層級: Lx` 標記；L2 子檔指路表；Supremacy（下層只可收緊，例外限門檻 ≤2x 與常設免審）；〈專案根本法〉LOCKED 僅 `[plan]` 刪改；Telegraphic 升 Max Compression。
  3. **§0 新增 `Crafts`**：跨倉通用坑標 `#職人候選`，由 `[套WF]` 稽核收件至 skill `agent-crafts`。
  4. **縮減**：Env self-check、`ARCHIVE.md` 索引、§2 `Sync Conflicts`（細節移 `agent-git-sync`）、§2.1 首條（納常設免審）；§1 `Plan` 補定案移 L1 與 L1 重組限 `[plan]`；`Stage-independent` 補 `(L1: [plan] only)`。
  5. **模板 2**：加 `層級: L3`；刪 B3／B4（中／長期目標移 L1）；B1 改草稿區。新 `COMPONENT_MAP.md.tmpl` 骨架。
  6. **解綁單檔自足**：模板改 `src/templates/online/*.tmpl` 實體檔直接複製覆蓋；hooks SSOT 唯 `scripts/hooks/*`；版本紀錄拆本檔。
  7. **分支 C v21→v22 遷移**：①中／長期目標搬 L1 ②`COMPONENT_MAP.md` 各條歸 L1／L2 ③標 `層級:` ④跨倉坑標 `#職人候選`；②④ 須逐項記結論與依據；`workflow_upgrade.py --finalize` 驗畢才覆蓋 `AGENTS.md`。
