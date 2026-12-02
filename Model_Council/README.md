<!-- AI AGENTS: Read ./AGENTS.md first, then ./LLM_MEMORY.md and ./COMPONENT_MAP.md.
     Do NOT write planning content into this file. -->

> - **Language and Encoding Standards**: All system files, code annotations, memory files (`LLM_MEMORY.md`), and handover logs for this project are uniformly encoded in **UTF-8** and **Traditional Chinese** by default.

# Model_Council

模型會審工作流：一道題目交由 Claude、Gemini 兩個中型模型獨立作答、交叉審查、修稿收斂，再由主 session 合併結論寫回既有多 agent 交接工作流。
