## Context

OpenSpec-Pro 当前有完整的 artifacts 创建和验证流程，但缺少开发过程中的质量保障机制。superpowers 项目提供了成熟的 TDD、子代理审查等技能。本设计将两者集成，在 OpenSpec 的规范驱动框架中融入 superpowers 的最佳实践。

**约束条件:**
- 保持 OpenSpec CLI 的核心工作流不变
- 新增技能独立模块化，可选使用
- 与现有 openspec-* 技能无缝集成

## Goals / Non-Goals

**Goals:**
- 新增 6 个 superpowers 技能模块
- 增强 2 个现有 openspec 技能（apply, verify）
- 实现每任务的 TDD 循环强制流程
- 实现两阶段审查（规格合规 → 代码质量）
- 实现完成前证据验证机制

**Non-Goals:**
- 不修改 OpenSpec CLI 本身
- 不改变 artifacts 结构（proposal/design/specs/tasks）
- 不创建新的命令行命令

## Decisions

### Decision 1: 技能组织方式和命名

**选择:** 使用 `openspec-sp-` 前缀命名新增技能，表示"OpenSpec Superpowers"

**理由:**
- 清晰表明这是 OpenSpec 项目中的 superpowers 集成
- 与现有 `openspec-` 技能命名保持一致
- 便于用户理解和追溯来源

**技能命名:**
- `openspec-sp-tdd`
- `openspec-sp-subagent-dev`
- `openspec-sp-code-review`
- `openspec-sp-git-worktree`
- `openspec-sp-verify-before-complete`
- `openspec-sp-reviewer` (agent)

### Decision 2: 命令组织方式和命名

**选择:** 新增命令与现有 opsx 命令放在同一目录，使用 `/opsx:sp-xxx` 命名

**理由:**
- 统一的命令入口（都在 opsx 目录下）
- 清晰区分基础工作流命令和 superpowers 增强命令
- 用户只需记住一个命令前缀 `/opsx:`

**命令命名:**
- `/opsx:sp-tdd` - 快速启动 TDD 模式
- `/opsx:sp-review` - 快速请求代码审查
- `/opsx:sp-worktree` - 创建隔离工作空间

**命令存放:**
```
.claude/commands/opsx/
├── apply.md
├── verify.md
├── new.md
├── ...
├── sp-tdd.md       (新增)
├── sp-review.md    (新增)
└── sp-worktree.md  (新增)
```

### Decision 3: TDD 集成方式

**选择:** 在 `openspec-apply-change` 中每任务调用 TDD 循环

**理由:**
- TDD 是开发过程的核心，应在 apply 阶段强制执行
- 每任务独立 TDD 循环确保测试覆盖

### Decision 4: 两阶段审查集成方式

**选择:** 在 `openspec-apply-change` 每任务中嵌入两阶段审查

**理由:**
- 规格审查确保实现符合 tasks.md 要求
- 质量审查确保代码可维护性
- 及早发现问题比最终验证更有效

### Decision 5: 命令与技能同步修改

**选择:** `/opsx:apply` 和 `/opsx:verify` 命令与对应技能保持一致

**理由:**
- 命令是技能入口点，需要保持一致
- 确保用户通过命令和技能调用行为一致

**修改内容:**
- `.claude/commands/opsx/apply.md` - 集成 TDD+ 两阶段审查调用
- `.claude/commands/opsx/verify.md` - 集成 verification-before-completion

### Decision 6: 审查清单来源

**选择:** 直接采用 superpowers 的 code-reviewer.md 模板

**理由:**
- 该模板已覆盖全面（Plan Alignment, Code Quality, Architecture, Documentation, Testing, Security, Performance）
- 问题分类清晰（Critical/Important/Suggestions）

## Risks / Trade-offs

**[Risk] 技能数量增加导致用户困惑** → 缓解：在 openspec-onboard 中说明新增技能用途

**[Risk] 每任务审查增加执行时间** → 缓解：子代理并发执行，实际时间增加有限

**[Risk] TDD 流程可能被视为繁琐** → 缓解：提供明确的价值说明和反模式文档

**[Risk] 与现有工作流不兼容** → 缓解：新增技能可选使用，不影响原有流程

## Migration Plan

1. 创建 6 个新增技能文件
2. 创建 1 个 agent 定义文件
3. 修改 2 个现有技能文件
4. 更新 openspec-onboard 技能说明新增能力
5. 端到端测试验证

## Open Questions

- 是否需要创建快速启动命令（如 `/superpowers:tdd`）？
- 是否需要将 superpowers 技能合并到 openspec 技能命名空间？
