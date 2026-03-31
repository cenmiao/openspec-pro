---
name: "OPSX: SP-Review"
description: Request code review using review checklist
category: Superpowers
tags: [superpowers, review, quality]
---

Request code review using the superpowers review checklist.

**Core Principle: Review early, review often.**

---

## Input

The argument after `/opsx:sp-review` is what to review (file, change, or description).

If no input provided, use **AskUserQuestion** to ask:
> "What code do you want to review? Specify the file, change, or describe what was implemented."

---

## Review Checklist Dimensions

### 1. Plan Alignment
- [ ] Implementation matches original plan/architecture/requirements
- [ ] Any deviations are justified and documented

### 2. Code Quality
- [ ] Proper error handling
- [ ] Type safety ensured
- [ ] Defensive programming
- [ ] Clear code organization
- [ ] Meaningful naming
- [ ] Maintainable

### 3. Architecture
- [ ] Follows SOLID principles
- [ ] Appropriate design patterns
- [ ] Loose coupling
- [ ] Extensibility considered
- [ ] Good integration with existing code

### 4. Documentation
- [ ] Appropriate comments
- [ ] Function/class documentation
- [ ] File headers accurate
- [ ] Follows project conventions

### 5. Testing
- [ ] Adequate test coverage
- [ ] Quality tests
- [ ] Edge cases covered
- [ ] Integration tests present

### 6. Security
- [ ] No obvious vulnerabilities
- [ ] Input validation
- [ ] No injection risks
- [ ] Sensitive data handled safely

### 7. Performance
- [ ] No obvious performance issues
- [ ] No unnecessary complexity
- [ ] Optimization opportunities noted

---

## Issue Classification

### Critical (Must Fix)
Blocking issues:
- Security vulnerabilities
- Functional defects
- Severe performance issues
- Data corruption risk

### Important (Should Fix)
Non-blocking but should fix:
- Code quality issues
- Insufficient test coverage
- Missing documentation

### Suggestions (Nice to Have)
Optional improvements:
- Code style refinements
- Naming improvements
- Refactoring opportunities

---

## Output Format

```markdown
## Code Review: <file/change>

### Summary
<Brief overview>

### Critical Issues
1. **<Issue description>**
   - Location: `file.ts:123`
   - Impact: <details>
   - Recommendation: <specific fix>

### Important Issues
1. **<Issue description>**
   - Location: `file.ts:456`
   - Recommendation: <specific fix>

### Suggestions
1. **<Issue description>**
   - Recommendation: <specific fix>

### What Was Done Well
- <positive feedback>
```

---

## Guardrails

- **Review ALL dimensions** - Don't skip any checklist category
- **Be specific** - Include file paths and line numbers
- **Actionable recommendations** - Every issue must have a fix suggestion
- **Acknowledge good work** - Include positive feedback

---

## Integration

- Use **openspec-sp-code-review** skill for the full review protocol
- After review, use **openspec-sp-subagent-dev** to fix identified issues
- Before final merge, run verification with **openspec-verify-change**
