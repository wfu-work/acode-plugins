# acode-plugins

这是 acode 原生插件的独立源码与静态发布目录（兼容 V1 与 V2 统一插件标准）。应用本身负责验证、安装与原生渲染；此仓库只维护纯声明式插件资源和可静态托管的目录，无需运行后端服务器。

## 官方插件列表（20 个）

### 配色主题与文件图标（8 个）
| 插件 | 版本 | 能力 | 说明 |
| --- | --- | --- | --- |
| `acode.midnight` | `1.1.1` | `color_theme` | Midnight Slate：深蓝灰界面、完整语法高亮与状态色。 |
| `acode.tokyo-night` | `1.0.0` | `color_theme` | Tokyo Night：深邃蓝紫夜色界面与高辨识度语法高亮。 |
| `acode.catppuccin-mocha` | `1.0.0` | `color_theme` | Catppuccin Mocha：柔和粉彩深色主题与低疲劳暖灰底色。 |
| `acode.catppuccin-latte` | `1.0.0` | `color_theme` | Catppuccin Latte：柔和低眩光暖浅色主题，与 Mocha 组成日夜配对。 |
| `acode.one-dark-pro` | `1.0.0` | `color_theme` | One Dark Pro：经典炭灰深色画布 `#282C34` 与高辨识度语法配色。 |
| `acode.github-light` | `1.0.0` | `color_theme` | GitHub Light：清爽纯白浅色主题与经典高可读语法配色。 |
| `acode.file-icons` | `1.1.1` | `icon_theme` | Tinted File Icons：全工作台 SVG 彩色文件与目录图标（含深浅色变体）。 |
| `acode.minimal-line-icons` | `1.0.0` | `icon_theme` | Minimal Line Icons：Mgso / SF Symbols 极简线性单色文件与目录图标（39 类轮廓，深浅色自适应）。 |

### 一体化语言套件（7 个）
| 插件 | 版本 | 能力 | 说明 |
| --- | --- | --- | --- |
| `acode.rust` | `2.0.0` | `language_server`, `snippets`, `agent_rules`, `configuration`, `views`, `status_bar` | Rust 完整开发套件：`rust-analyzer` 跳转悬停 + 8 个 Rust 片段 + `Cargo.toml` AI 规范 + 三合一速查。 |
| `acode.go` | `2.0.0` | `language_server`, `snippets`, `agent_rules`, `configuration`, `views`, `status_bar` | Go 完整开发套件：`gopls` 全功能导航/格式化 + 10 个 Go 1.22+ 片段 + `go.mod` AI 规范 + 速查。 |
| `acode.typescript` | `2.0.0` | `language_server`, `snippets`, `agent_rules`, `configuration`, `views`, `status_bar` | TypeScript / React 完整套件：`typescript-language-server` 跳转悬停 + 10 个 TS/React 片段 + 严格类型 AI 规范 + 速查。 |
| `acode.python` | `2.0.0` | `language_server`, `snippets`, `agent_rules`, `configuration`, `views`, `status_bar` | Python 完整开发套件：`Pyright`/`Basedpyright` 跳转悬停 + 9 个 Python 3.11+ 片段 + Ruff/Pytest AI 规范 + 速查。 |
| `acode.java` | `1.1.1` | `language_server`, `views`, `status_bar` | Java 语言支持：本机 JDK 21+ 轻量跳转与可选 JDT LS Maven 增强模式 + 速查表。 |
| `acode.vue` | `1.1.1` | `language_server`, `views`, `status_bar` | Vue 3 语言支持：本机 Vue 语言工具 `.vue` 跳转 + 配置速查。 |
| `acode.angular` | `1.1.1` | `language_server`, `views`, `status_bar` | Angular 语言支持：本机 Angular 语言服务外部 HTML 模板跳转 + 配置速查。 |

### 跨语言工程与 AI 套件（5 个）
| 插件 | 版本 | 能力 | 说明 |
| --- | --- | --- | --- |
| `acode.gitignore` | `2.0.0` | `gitignore_templates`, `file_templates`, `agent_rules`, `configuration`, `views` | Git 工程与忽略套件：离线 `.gitignore` + PR/Changelog/`.gitattributes`/Bug 模板 + Conventional Commits AI 规范 + Git 急救速查。 |
| `acode.project-templates` | `2.0.0` | `file_templates`, `snippets`, `configuration`, `views` | 项目脚手架 & DevOps 套件：`.editorconfig`、`LICENSE`、多阶段 `Dockerfile`、`docker-compose.yml`、`.dockerignore`、`ci.yml` 与 8 个 Docker/CI 片段。 |
| `acode.ai-agent-templates` | `1.0.0` | `file_templates`, `configuration`, `views` | AI 智能体指令模板：一键生成 `CLAUDE.md`、`AGENTS.md`、`GEMINI.md`、`QWEN.md`、`copilot-instructions.md`。 |
| `acode.security-review-pack` | `1.0.0` | `agent_rules`, `configuration`, `views`, `status_bar` | 安全审计 & Code Review AI 套件：OWASP Top 10 / 密钥防泄漏 / 分级审查规范 + Top 10 自查清单（支持按需开关）。 |
| `acode.markdown-pack` | `1.0.0` | `snippets`, `file_templates`, `views` | Markdown & 架构文档套件：10 个 Mermaid/Alert/表格片段 + RFC/ADR/README 模板。 |

## 构建与单一真源校验

`plugin.json` 自包含 `summary`、`author`、`license`、`icon`、`readme` 与 `min_acode_version`，`docs/catalog.json`（`schema_version: 2`）由构建脚本自动派生 `capabilities`、`size_bytes`、`swatches` 与 `sha256`：

```sh
python3 tools/build_catalog.py
python3 tools/build_catalog.py --check --host-bin /path/to/acode
```

传入 `--host-bin` 时，构建脚本会调用宿主无头校验命令 `acode --validate-plugin` 对所有产物执行与客户端 100% 一致的解析、PNG/SVG 安全校验与资源完整性验收。旧版本包默认保留在 `docs/packages/` 中，保证使用旧缓存目录的客户端仍可正常下载。
