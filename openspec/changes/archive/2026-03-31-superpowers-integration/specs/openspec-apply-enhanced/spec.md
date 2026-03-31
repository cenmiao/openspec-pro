## MODIFIED Requirements

### Requirement: TDD 循环集成
在 `openspec-apply-change` 中每任务执行 TDD 循环

**原有行为:**
直接使用 Bash 工具执行任务

**新行为:**
对 tasks.md 中每个任务：
1. 使用 `openspec-sp-tdd` 技能执行 TDD 循环
2. 写失败测试 → 确认失败 → 写最小实现 → 确认通过 → 重构

#### Scenario: 每任务 TDD 强制
- **WHEN** 执行 tasks.md 中的任务
- **THEN** 必须使用 TDD 循环，禁止直接写实现代码

### Requirement: 规格审查集成
在 `openspec-apply-change` 中每任务执行规格审查

**原有行为:**
无审查机制

**新行为:**
TDD 完成后，使用 `openspec-sp-subagent-dev` 的规格审查：
- 子代理确认实现符合 tasks.md 规格
- ✅ 通过 → 继续
- ❌ 失败 → 修复后重试

#### Scenario: 规格审查触发
- **WHEN** TDD 循环完成
- **THEN** 触发规格合规审查

#### Scenario: 规格缺口处理
- **WHEN** 规格审查失败
- **THEN** 修复规格缺口后重试审查

### Requirement: 质量审查集成
在 `openspec-apply-change` 中每任务执行质量审查

**原有行为:**
无审查机制

**新行为:**
规格审查通过后，使用 `openspec-sp-subagent-dev` 的质量审查：
- 子代理确认代码质量
- ✅ 通过 → 继续
- ❌ 失败 → 修复后重试

#### Scenario: 质量审查触发
- **WHEN** 规格审查通过
- **THEN** 触发代码质量审查

#### Scenario: 质量问题处理
- **WHEN** 质量审查失败
- **THEN** 修复质量问题后重试审查

### Requirement: 任务状态更新
审查通过后更新任务状态

**原有行为:**
直接更新复选框

**新行为:**
两阶段审查通过后：
- 更新 tasks.md 复选框 `- [ ]` → `- [x]`
- 提交更改

#### Scenario: 任务完成标记
- **WHEN** TDD + 两阶段审查通过
- **THEN** 更新 tasks.md 复选框并提交
