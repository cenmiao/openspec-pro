## ADDED Requirements

### Requirement: TDD 铁律
所有生产代码必须先有失败测试

#### Scenario: 写测试前不写实现
- **WHEN** 开始实现新功能
- **THEN** 必须先写测试并确认失败

#### Scenario: 验证测试失败
- **WHEN** 运行新测试
- **THEN** 必须读取失败输出并确认失败原因符合预期

### Requirement: TDD 循环流程
每个功能点遵循红/绿/重构循环

#### Scenario: Red 阶段
- **WHEN** 编写新测试
- **THEN** 测试必须失败，确认失败原因正确

#### Scenario: Green 阶段
- **WHEN** 测试失败已确认
- **THEN** 编写最小实现让测试通过

#### Scenario: Refactor 阶段
- **WHEN** 测试通过
- **THEN** 重构代码改进结构，保持测试通过

### Requirement: 测试质量标准
测试必须 minimal、clear、真实

#### Scenario: 单行为测试
- **WHEN** 编写测试
- **THEN** 每个测试只测试一个行为

#### Scenario: 清晰命名
- **WHEN** 命名测试
- **THEN** 测试名清晰表达被测试行为

#### Scenario: 避免 mock
- **WHEN** 编写测试
- **THEN** 使用真实代码，除非不可避免

### Requirement: 完成前验证
每个 TDD 循环必须验证完成

#### Scenario: 测试先失败验证
- **WHEN** 完成实现
- **THEN** 验证每个测试都先看过失败

#### Scenario: 测试覆盖验证
- **WHEN** 完成实现
- **THEN** 验证每个实现都有对应测试

#### Scenario: 所有测试通过
- **WHEN** 完成实现
- **THEN** 所有测试必须通过
