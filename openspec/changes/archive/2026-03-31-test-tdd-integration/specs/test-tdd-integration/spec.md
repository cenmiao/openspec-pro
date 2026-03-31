## ADDED Requirements

### Requirement: 字符串反转功能
系统 SHALL 提供一个字符串反转函数，将输入字符串按字符顺序反转后返回。

#### Scenario: 正常字符串反转
- **WHEN** 用户输入 "hello"
- **THEN** 系统返回 "olleh"

#### Scenario: 空字符串处理
- **WHEN** 用户输入空字符串 ""
- **THEN** 系统返回空字符串 ""

#### Scenario: 包含特殊字符的字符串
- **WHEN** 用户输入 "a@b#c"
- **THEN** 系统返回 "c#b@a"

### Requirement: TDD 流程验证
开发过程 SHALL 遵循 TDD 红/绿/重构循环，每个功能必须先写失败测试再实现。

#### Scenario: 测试先于实现
- **WHEN** 开始实现新功能
- **THEN** 先编写失败测试，再编写实现代码

#### Scenario: 验证失败原因
- **WHEN** 运行测试
- **THEN** 测试失败原因与预期一致

### Requirement: 两阶段审查机制
每任务完成后 SHALL 执行两阶段审查：规格合规审查 → 代码质量审查。

#### Scenario: 规格合规审查通过
- **WHEN** 实现完成
- **THEN** 审查确认实现与 tasks.md 规格一致

#### Scenario: 代码质量审查通过
- **WHEN** 规格合规审查通过
- **THEN** 审查代码质量（错误处理、类型安全、架构、文档、测试、安全、性能）
