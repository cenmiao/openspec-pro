## ADDED Requirements

### Requirement: Git Worktree 目录选择
选择 worktree 目录有明确优先级

#### Scenario: 检查已有目录
- **WHEN** 创建 worktree
- **THEN** 优先检查 `.worktrees/` 或 `worktrees/` 目录

#### Scenario: 检查 CLAUDE.md 偏好
- **WHEN** 没有已有目录
- **THEN** 检查 CLAUDE.md 中的偏好设置

#### Scenario: 询问用户
- **WHEN** 没有已有目录且没有偏好
- **THEN** 询问用户选择目录位置

### Requirement: 安全验证
创建 worktree 前必须验证安全

#### Scenario: 验证 git ignore
- **WHEN** 选择项目目录
- **THEN** 使用 `git check-ignore` 验证目录是否被忽略

#### Scenario: 添加到 gitignore
- **WHEN** 目录未被忽略
- **THEN** 添加到 `.gitignore` 并提交

### Requirement: Worktree 创建流程
按步骤创建 worktree

#### Scenario: 执行创建命令
- **WHEN** 验证通过
- **THEN** 执行 `git worktree add "$path" -b "$branch"`

#### Scenario: 项目 setup
- **WHEN** worktree 创建完成
- **THEN** 运行项目 setup（如 npm install, cargo build）

#### Scenario: 基线测试验证
- **WHEN** setup 完成
- **THEN** 验证基线测试通过

#### Scenario: 报告位置
- **WHEN** worktree 就绪
- **THEN** 报告完整路径位置
