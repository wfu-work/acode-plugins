# Git 忽略模板来源

`package/templates.json` 的 `body` 来自 [github/gitignore](https://github.com/github/gitignore) 的固定提交 [`eeb775f7cbd229e8cd487ef06a1176dc239201d9`](https://github.com/github/gitignore/commit/eeb775f7cbd229e8cd487ef06a1176dc239201d9)。仅移除了 macOS 模板中包含字面回车字符的 `Icon[CR]` 和 `.HFS+ Private Directory Data[CR]` 两条规则，以符合插件的纯文本约束；其余正文不变。插件添加了模板名和简体中文说明。上游采用 CC0 1.0，见 [LICENSE.upstream](LICENSE.upstream)。

| 模板 | 上游文件 |
| --- | --- |
| Go | `Go.gitignore` |
| Node | `Node.gitignore` |
| Python | `Python.gitignore` |
| Java | `Java.gitignore` |
| Maven | `Maven.gitignore` |
| Rust | `Rust.gitignore` |
| macOS | `Global/macOS.gitignore` |

插件无需联网获取模板。更新规则时应固定新的提交、记录来源、递增插件版本并重新生成目录。
