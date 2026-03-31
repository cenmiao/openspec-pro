## Why

OpenSpec-Pro 目前缺少超能力的核心开发实践：TDD 流程、子代理驱动开发和两阶段验证机制。此集成将 superpowers 的成熟工作流融入 OpenSpec 的规范驱动架构，实现高质量的 AI 辅助开发。

## What Changes

- **新增 6 个技能**：TDD 循环、子代理驱动开发、代码审查、Git worktree、完成前验证、审查代理（命名：`openspec-sp-xxx`）
- **新增 3 个命令**：`/opsx:sp-tdd`、`/opsx:sp-review`、`/opsx:sp-worktree`（与现有 opsx 命令同目录）
- **增强 2 个现有技能**：`openspec-apply-change` 集成 TDD+ 两阶段审查，`openspec-verify-change` 集成验证前验证
- **同步修改 2 个现有命令**：`/opsx:apply` 和 `/opsx:verify` 与技能保持一致

## Capabilities

### New Capabilities
- `openspec-sp-tdd`: TDD 红/绿/重构循环，铁律"先失败测试后实现"
- `openspec-sp-subagent-dev`: 子代理驱动开发 + 规格合规 + 代码质量两阶段审查
- `openspec-sp-code-review`: 基于审查清单的代码审查流程
- `openspec-sp-git-worktree`: Git worktree 隔离工作空间管理
- `openspec-sp-verify-before-complete`: 完成前必须有验证证据
- `openspec-sp-reviewer`: 专业代码审查代理定义

### New Commands
- `/opsx:sp-tdd`: 快速启动 TDD 模式
- `/opsx:sp-review`: 快速请求代码审查
- `/opsx:sp-worktree`: 创建隔离工作空间

### Modified Capabilities
- `openspec-apply`: 每任务执行需经过 TDD 循环 + 两阶段审查
- `openspec-verify`: 验证流程增加 verification-before-completion 检查

## Impact

- **新增 skills**: `.claude/skills/openspec-sp-tdd/`, `.claude/skills/openspec-sp-subagent-dev/`, `.claude/skills/openspec-sp-code-review/`, `.claude/skills/openspec-sp-git-worktree/`, `.claude/skills/openspec-sp-verify-before-complete/`
- **新增 commands**: `.claude/commands/opsx/sp-tdd.md`, `.claude/commands/opsx/sp-review.md`, `.claude/commands/opsx/sp-worktree.md`
- **新增 agent**: `.claude/agents/openspec-sp-reviewer.md`
- **修改 skills**: `.claude/skills/openspec-apply-change/`, `.claude/skills/openspec-verify-change/`
- **修改 commands**: `.claude/commands/opsx/apply.md`, `.claude/commands/opsx/verify.md`
- **工作流变化**: apply 阶段每任务增加 TDD 和两阶段审查步骤，verify 阶段增加证据验证
- **更新 onboard**: `.claude/skills/openspec-onboard/SKILL.md` 增加 Superpowers 命令参考

## Status

**Implementation: Complete (17/17 tasks)**

所有任务和端到端测试已通过：
- ✅ TDD 循环验证（test-tdd-integration change）
- ✅ 两阶段审查验证（Stage 1: 规格合规，Stage 2: 代码质量）
- ✅ verification-before-completion 验证
