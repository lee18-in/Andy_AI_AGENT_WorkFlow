---
name: agent-crafts
description: >-
  Cross-repo craft know-how layer (職人層) for multi-agent workflow projects:
  verified OS/tool/language pitfalls and practices (Windows Git Bash/MSYS2,
  macOS shell, remote-driven agent sessions). Load the matching topic file when
  a task touches that environment (writing shell scripts, running tests on
  Windows/macOS, driving local CLI via remote agents), or when collecting
  `#職人候選` entries during a [套WF] audit.
license: MIT
---

# agent-crafts — 職人層（跨倉通用訣竅）

> SSOT：Playbook 母倉 `crafts/*.md`（`scripts/sync_skills.sh` 同步至本 skill `crafts/`）。職人層＝預設做法，非法；專案 L1／L2 優先（衝突時於該倉 `COMPONENT_MAP.md` 記例外＋原因）。

## 主題索引（按需只讀對應檔）

| 檔 | 觸發情境 |
|-|-|
| `crafts/windows-gitbash.md` | Windows 跑 shell／test、Git Bash 路徑轉換、symlink |
| `crafts/macos-shell.md` | macOS `/bin/sh`（bash 3.2）寫 script、`/var` 暫存路徑 |
| `crafts/remote-agent.md` | 經遠端代理（Duet／Remote Control）驅動本機 CLI 跑多倉長流程 |

## 條目格式（1 條 1 列）

`編號｜情境｜做法｜為什麼｜驗證方式＋日期｜適用環境版本｜來源倉`；編號 `CR-<主題>-NNN`，永不重用。

## 收件流程（[套WF] 稽核）

1. `workflow_scan.py` 列各倉 `CRAFT_CANDIDATES=N`（`COMPONENT_MAP.md`／`docs/*.md` 內 `#職人候選`）。
2. 收錄門檻：OS／工具／語言類驗證 1 次即收；領域類（特定開發板／框架）≥2 倉才收；**無實際驗證紀錄禁收**；禁只憑日誌。
3. 母倉 agent 寫入 `crafts/<主題>.md`（改 skill 內容走一般 §2.1 審閱，可批次）→ `sh scripts/sync_skills.sh`。
4. 原倉由該倉下手 agent 改 1 行指路 `→ 已收入 CR-xxx`（§4 禁母倉跨倉改）。

## 維護

- 逾期未複驗 → 稽核標「待複驗」；OS／工具已修 → 退役移母倉 `ARCHIVE.md`。
- 可機判訣竅 → 優先固化成 script／test，職人層留 1 行指路。
