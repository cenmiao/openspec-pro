## ADDED Requirements

### Requirement: 子代理驱动开发流程
每任务使用独立子代理实现 + 两阶段审查

#### Scenario: 初始化任务
- **WHEN** 开始新任务
- **THEN** 读取 plan/tasks，提取任务详情，创建 TodoWrite

#### Scenario: 子代理实现
- **WHEN** 执行任务
- **THEN** 子代理实现、测试、提交、自审

### Requirement: 规格合规审查（阶段 1）
实现后必须先通过规格审查

#### Scenario: 调度规格审查子代理
- **WHEN** 实现完成
- **THEN** 调度审查子代理确认代码符合规格

#### Scenario: 规格缺口修复
- **WHEN** 规格审查失败
- **THEN** 实现子代理修复规格缺口后重试

#### Scenario: 规格审查通过
- **WHEN** 规格审查通过
- **THEN** 进入质量审查阶段

### Requirement: 代码质量审查（阶段 2）
规格审查通过后进行质量审查

#### Scenario: 调度质量审查子代理
- **WHEN** 规格审查通过
- **THEN** 调度审查子代理确认代码质量

#### Scenario: 质量问题修复
- **WHEN** 质量审查失败
- **THEN** 实现子代理修复质量问题后重试

#### Scenario: 质量审查通过
- **WHEN** 质量审查通过
- **THEN** 标记任务完成

### Requirement: 审查顺序约束
两阶段审查必须按顺序执行

#### Scenario: 禁止跳过规格审查
- **WHEN** 开始审查
- **THEN** 禁止跳过规格审查直接进行质量审查

#### Scenario: 禁止顺序颠倒
- **WHEN** 规格审查未通过
- **THEN** 禁止开始质量审查

### Requirement: 模型选择策略
根据任务类型选择合适模型

#### Scenario: 简单任务模型
- **WHEN** 执行简单任务
- **THEN** 使用廉价模型

#### Scenario: 集成工作模型
- **WHEN** 执行集成工作
- **THEN** 使用标准模型

#### Scenario: 设计审查模型
- **WHEN** 进行设计或审查
- **THEN** 使用最强能力模型

### Requirement: 任务完成
审查通过后完成任务

#### Scenario: 标记任务完成
- **WHEN** 两阶段审查通过
- **THEN** 在 TodoWrite 标记任务完成

#### Scenario: 最终审查
- **WHEN** 所有任务完成
- **THEN** 调度最终审查子代理进行完整审查
