# Claude Skills

社区第三方 Claude / Claude Code Skill 精选（不含 Anthropic 官方 `anthropics/skills`，那套已同步在 [`../muse/`](../muse/) 下）。2026-12-13 搜集，star 数为当日快照。

## 目录约定

- `skills/` — 自有 Skill（暂无）
- [`third-party/`](third-party/) — 第三方 Skill，许可证明确允许再分发的整份收录并保留 LICENSE
- [`docs/linked-only.md`](docs/linked-only.md) — 许可不明确或体积过大、只给链接的索引

## 已同步（7 个，详见 third-party/README.md）

| Skill | 用途 |
|---|---|
| [superpowers](third-party/superpowers/) | 完整的软件开发方法论 + 可组合 Skill（brainstorming、TDD、调试、计划等） |
| [addyosmani-agent-skills](third-party/addyosmani-agent-skills/) | 生产级工程 Skill：define → plan → build → verify → review → ship 全流程质量门 |
| [humanizer](third-party/humanizer/) | 去除英文文本的 AI 生成痕迹，让写作更像真人 |
| [emilkowalski-skills](third-party/emilkowalski-skills/) | 设计师/工程师的 UI 与动效判断 Skill（Vercel/Linear 经验） |
| [obsidian-skills](third-party/obsidian-skills/) | 教 agent 使用 Obsidian 与 Markdown / Bases / JSON Canvas 开放格式 |
| [claude-bughunter](third-party/claude-bughunter/) | 授权渗透/漏洞挖掘 Skill 包（85 个 Skill、红队与 bug hunting 模式库） |

## 说明

- 同步方式：`git clone --depth 1` 后删除 `.git`、`__pycache__`、`*.pyc` 和单个 >2MB 的媒体文件；清理后仍 >8MB 的只给链接（见 linked-only）。
- 不少 Skill 本身跨平台（也支持 Codex 等其他 agent），本仓库按其主要定位归到一个平台，避免重复收录。
- 安装/启用方式以各 Skill 目录内的上游 README 为准；其中含 hooks/scripts 的（如 superpowers、addyosmani-agent-skills），启用前请先自行审阅脚本，不要盲目运行。
