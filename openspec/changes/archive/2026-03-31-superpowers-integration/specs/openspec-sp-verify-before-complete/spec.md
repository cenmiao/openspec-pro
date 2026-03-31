## ADDED Requirements

### Requirement: 完成前必须验证
任何完成报告前必须有验证证据

#### Scenario: 选择验证方法
- **WHEN** 准备报告完成
- **THEN** 根据变更内容选择验证方法（测试/编译/症状修复）

#### Scenario: 执行验证
- **WHEN** 验证方法确定
- **THEN** 执行验证并读取输出

#### Scenario: 证据确认
- **WHEN** 验证完成
- **THEN** 确认断言有证据支持

### Requirement: 禁止的词汇
完成报告不使用模糊词汇

#### Scenario: 模糊词汇检查
- **WHEN** 输出完成报告
- **THEN** 不使用 "should"、"probably"、"seems like"

#### Scenario: 信心不等于证据
- **WHEN** 输出完成报告
- **THEN** 不使用 "I'm confident" 作为证据

### Requirement: 响应审查反馈模式
正确处理验证反馈

#### Scenario: 完整阅读反馈
- **WHEN** 收到验证反馈
- **THEN** 阅读完整反馈，不立即反应

#### Scenario: 复述需求
- **WHEN** 收到验证反馈
- **THEN** 用自己的话复述需求（或询问确认）

#### Scenario: 验证反馈真实性
- **WHEN** 收到验证反馈
- **THEN** 验证反馈与代码库实际相符

#### Scenario: 技术评估
- **WHEN** 收到验证反馈
- **THEN** 评估技术正确性

#### Scenario: 响应反馈
- **WHEN** 完成评估
- **THEN** 响应：技术确认或合理反驳

#### Scenario: 逐个实现
- **WHEN** 实现修复
- **THEN** 逐个实现，逐个测试

### Requirement: 禁止的表演性回应
不使用表演性同意

#### Scenario: 禁止表演性同意
- **WHEN** 收到验证反馈
- **THEN** 不使用 "You're absolutely right!" 等表演性回应

#### Scenario: 禁止未验证就实现
- **WHEN** 收到验证反馈
- **THEN** 不在验证前说 "Let me implement that now"
