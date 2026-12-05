# AI 智能体指令模板

为 acode 内置的 5 个主流编程智能体提供开箱即用的项目级指令文件（Soul Files）模板，帮助团队快速统一代码风格、目录约定与验收门禁。

## 内置模板

- **`CLAUDE.md`**：适配 Claude Agent，涵盖架构约定、最小改动原则与验收命令。
- **`AGENTS.md`**：适配 Codex 与多智能体通用标准，沉淀构建/测试命令与代码规范。
- **`GEMINI.md`**：适配 Gemini CLI，规范上下文查阅顺序与变更验证流程。
- **`QWEN.md`**：适配 Qwen Code，约定中文沟通、模块边界与安全修改准则。
- **`copilot-instructions.md`**：适配 GitHub Copilot（生成后可移入 `.github/copilot-instructions.md`）。

## 安全说明

- 所有模板均采用 `create_only` 模式，仅在工作区根目录尚无同名文件时创建，绝不覆盖已有规则。
- 纯声明式数据插件，不执行任何外部脚本。
