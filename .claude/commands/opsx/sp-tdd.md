---
name: "OPSX: SP-TDD"
description: Start TDD cycle for implementing new functionality
category: Superpowers
tags: [superpowers, tdd, testing]
---

Start TDD (Test-Driven Development) cycle for implementing new functionality.

**Core Rule: NO PRODUCTION CODE WITHOUT A FAILING TEST FIRST**

---

## Input

The argument after `/opsx:sp-tdd` is the functionality to implement.

If no input provided, use **AskUserQuestion** to ask:
> "What functionality do you want to implement? Describe the behavior you want to add."

---

## TDD Cycle

### 1. Red - Write Failing Test

1. Write a test for the new behavior
   - Test ONE behavior only
   - Clear, descriptive name
   - Use real code (avoid mocks unless unavoidable)

2. Run the test and verify failure
   - Read the test output
   - Confirm the failure reason matches expectation
   - Do NOT proceed until failure is confirmed

### 2. Green - Write Minimal Implementation

1. Write the minimum code to make the test pass
   - No over-engineering
   - Just enough to pass

2. Run tests and verify success
   - Read the test output
   - Confirm the test passes
   - Confirm no other tests are broken

### 3. Refactor

1. Improve code structure
   - Eliminate duplication
   - Improve naming
   - Simplify logic

2. Keep all tests passing
   - Run full test suite
   - Confirm all tests still pass

---

## Before Completion Checklist

Before marking as complete, verify:

- [ ] Every test was seen failing first (Red phase)
- [ ] Every implementation has corresponding test
- [ ] All tests pass
- [ ] Code is refactored

**Forbidden phrases:**
- "should pass" → Actually run the test
- "looks good" → Read the test output
- "I'm confident" → Confidence ≠ evidence

---

## Output Format

```markdown
## TDD Cycle: <functionality>

### Red Phase
- Test: `<test-name>`
- Status: ❌ Failed as expected
- Failure reason: <details>

### Green Phase
- Implementation: <brief description>
- Status: ✅ Passed

### Refactor Phase
- Changes: <what was refactored>
- Status: ✅ All tests passing

### Verification
- [x] Test seen failing first
- [x] Implementation has test
- [x] All tests pass
```

---

## Guardrails

- **Do NOT write production code before test fails**
- **Do NOT accept "should pass" without running test**
- **Do NOT skip the Refactor phase**
- If test won't fail as expected, investigate why before proceeding
- If implementation is unclear, ask for clarification

---

## Integration

- Use **openspec-sp-tdd** skill for the full TDD protocol
- After TDD complete, consider using **openspec-sp-subagent-dev** for review
- For final verification, use **openspec-sp-verify-before-complete**
