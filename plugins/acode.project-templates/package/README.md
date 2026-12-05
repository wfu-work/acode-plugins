# 项目脚手架 & DevOps 套件

将原 `项目常用文件模板` 与 `Docker & CI/CD 工程套件` 去重合并为单一官方插件，一站式提供新项目初始化脚手架、容器编排与 CI/CD 片段。

## 核心能力
- **7 个安全工程模板**（拒绝覆盖已有文件、拒绝符号链接）：
  - 基础规范：`.editorconfig`、`LICENSE`（MIT）
  - 容器与编排：`Dockerfile (Rust 多阶段)`、`Dockerfile (Node.js 多阶段)`、`docker-compose.yml`、`.dockerignore`（安全追加）
  - 持续集成：`ci.yml`（GitHub Actions CI 骨架）
- **8 个 Docker / YAML 代码片段**：
  - Dockerfile：`dfnode`、`dfgo`、`dfpy`、`dfhealth`
  - GitHub Actions / Compose：`ghci`、`ghrust`、`ghmatrix`、`dcsvc`
- **偏好设置与双速查视图**：统一管理缩进风格、基础镜像偏好、非 root 约束，并随时查看 Docker/CI 常用命令与模板策略。

## 启用方法
点击上方 **安装** 即可在插件详情页一键生成各类工程文件，并在 `Dockerfile` / `.yml` / `.yaml` 文件中展开 DevOps 代码片段。
