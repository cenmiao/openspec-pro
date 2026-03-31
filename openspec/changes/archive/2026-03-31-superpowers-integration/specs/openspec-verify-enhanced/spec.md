## MODIFIED Requirements

### Requirement: Verification-Before-Completion 集成
在 `openspec-verify-change` 输出完成报告前执行验证

**原有行为:**
三维验证（Completeness/Correctness/Coherence）完成后直接输出报告

**新行为:**
在输出任何完成报告前：
1. 选择验证方法（测试套件/编译/症状修复）
2. 执行验证，读取输出
3. 确认断言有证据支持
4. 然后才能输出完成报告

#### Scenario: 验证方法选择
- **WHEN** 准备输出完成报告
- **THEN** 根据变更内容选择验证方法

#### Scenario: 验证执行
- **WHEN** 验证方法确定
- **THEN** 执行验证并读取输出

#### Scenario: 证据支持确认
- **WHEN** 验证完成
- **THEN** 确认所有断言有证据支持

### Requirement: 禁止的模糊词汇
在验证报告中使用精确语言

**原有行为:**
无语言约束

**新行为:**
- 不使用 "should"、"probably"、"seems like"
- 不使用 "I'm confident"（信心≠证据）

#### Scenario: 模糊词汇检查
- **WHEN** 输出验证报告
- **THEN** 不使用模糊词汇

### Requirement: Receiving-Code-Review 响应模式集成
处理验证反馈时采用正确响应模式

**原有行为:**
无响应模式约束

**新行为:**
处理验证反馈时：
1. 阅读完整反馈，不立即反应
2. 用自己的话复述需求（或询问确认）
3. 验证反馈与代码库实际相符
4. 评估技术正确性
5. 响应：技术确认或合理反驳
6. 逐个实现，逐个测试

#### Scenario: 完整阅读反馈
- **WHEN** 收到验证反馈
- **THEN** 阅读完整反馈，不立即反应

#### Scenario: 复述需求
- **WHEN** 收到验证反馈
- **THEN** 用自己的话复述需求或询问确认

### Requirement: 禁止的表演性回应
处理验证反馈时不使用表演性同意

**原有行为:**
无禁止的回应模式

**新行为:**
禁止以下回应：
- "You're absolutely right!"
- "Great point!" / "Excellent feedback!"
- "Let me implement that now"（未验证前）

#### Scenario: 禁止表演性回应
- **WHEN** 收到验证反馈
- **THEN** 不使用表演性同意词汇
