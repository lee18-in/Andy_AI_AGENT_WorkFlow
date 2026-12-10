<!-- AI AGENTS: Read ./AGENTS.md first, then ./LLM_MEMORY.md and ./COMPONENT_MAP.md.
     Do NOT write planning content into this file. -->

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

# Model_Council

模型會審工作流：一道題目交由 Claude、Gemini 兩個中型模型先各自獨立作答，合併成一份（預設 Claude），再輪流審查修改到審閱方都無異議（卡關超過 3 輪就交由使用者裁決），結論寫回既有多 agent 交接工作流。需要更多觀點時，可另加 Codex（O）與 Grok（G）一起盲抽；合併可交給任一家，審改由 Claude、Gemini 其中一家或兩家輪流。打 `[會審]` 會跳出選單逐步挑選，熟悉後可直接打代號快速啟動。
