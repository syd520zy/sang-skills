# Codex Skills

社区第三方 OpenAI Codex（及兼容 `SKILL.md` 的 coding agent）Skill 精选，不含 OpenAI 官方目录 `openai/skills`。2026-12-13 搜集，star 数为当日快照。

## 目录约定

- `skills/` — 自有 Skill（暂无）
- [`third-party/`](third-party/) — 第三方 Skill，许可证明确允许再分发的整份收录并保留 LICENSE
- [`docs/linked-only.md`](docs/linked-only.md) — 许可不明确或体积过大、只给链接的索引

## 已同步（7 个，详见 third-party/README.md）

| Skill | 用途 |
|---|---|
| [mattpocock-skills](third-party/mattpocock-skills/) | 面向真实工程的日常 agent Skill（TypeScript 圈作者的 `.agents` 目录） |
| [frontend-slides](third-party/frontend-slides/) | 用 coding agent 做精美 HTML 演示文稿（也可由 PPT 转换） |
| [khazix-skills](third-party/khazix-skills/) | 数字生命卡兹克的中文 Skill 合集：多模型协作、写作、存储分析等 |
| [waza](third-party/waza/) | Tw93 的工程习惯 Skill 化（Claude Code / Codex 等） |
| [dimillian-codex-skills](third-party/dimillian-codex-skills/) | Codex 专用 Skill 集：Apple 平台、SwiftUI、GitHub 工作流、审查 swarm |
| [illyism-seo-skills](third-party/illyism-seo-skills/) | 32 个 SEO `SKILL.md` 工作流（技术 SEO、内容、营销） |
| [product-engineer-skills](third-party/product-engineer-skills/) | 产品工程 Skill：用户研究、点击路径计数、UX 预算、A/B 测试 |

## 说明

- 同步方式：`git clone --depth 1` 后删除 `.git`、`__pycache__`、`*.pyc` 和单个 >2MB 的媒体文件；清理后仍 >8MB 的只给链接（见 linked-only）。Codex 社区几个 star 很高的包（ui-ux-pro-max、caveman、wshobson/agents、planning-with-files）都因此只给链接。
- 不少 Skill 本身跨平台（也支持 Claude Code 等），本仓库按其主要定位归到一个平台，避免重复收录；上表每个的 README 都写了 Codex 用法。
- 安装/启用方式以各 Skill 目录内的上游 README 为准；含 scripts 的启用前请先自行审阅，不要盲目运行。
