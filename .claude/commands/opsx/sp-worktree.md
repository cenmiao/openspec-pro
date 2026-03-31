---
name: "OPSX: SP-Worktree"
description: Create isolated git worktree for development
category: Superpowers
tags: [superpowers, git, workflow]
---

Create isolated git worktree workspace before starting implementation.

**Core Principle: Systematic directory selection + safety verification = reliable isolation**

---

## Input

The argument after `/opsx:sp-worktree` is the branch/feature name.

If no input provided, use **AskUserQuestion** to ask:
> "What branch do you want to work on? This will be used for the worktree directory name."

---

## Workflow

### Step 1: Directory Selection

**Priority order:**

1. **Check existing directories**
   - Check if `.worktrees/` exists
   - Check if `worktrees/` exists
   - Use existing structure

2. **Check CLAUDE.md preferences**
   - Read project's `CLAUDE.md` or `.claude.md`
   - Look for worktree directory preference

3. **Ask user**
   - If neither exists, ask for preferred location

### Step 2: Safety Verification (REQUIRED)

**Verify directory is git-ignored:**

```bash
git check-ignore <worktree-path>
```

**If ignored:** ✅ Continue

**If NOT ignored:**
```bash
# Add to .gitignore
echo "worktrees/" >> .gitignore
git add .gitignore
git commit -m "Ignore worktrees directory"
```

**Jesse's Rule:** Fix broken things immediately. If .gitignore is missing, fix it now.

### Step 3: Create Worktree

```bash
git worktree add "<full-path>" -b "<branch-name>"
```

**Branch naming:**
- Feature: `feature/<name>`
- Bugfix: `bugfix/<name>`
- Experiment: `experiment/<name>`

### Step 4: Project Setup

Run setup based on project type:

```bash
# Node.js
npm install

# Python
pip install -r requirements.txt

# Rust
cargo build

# Go
go mod download
```

### Step 5: Baseline Test Verification

Run project tests to confirm environment is working:

```bash
# Node.js
npm test

# Python
pytest

# Rust
cargo test
```

**Must confirm:** Baseline tests pass, environment ready.

### Step 6: Report Location

```
Worktree ready at <full-path>
Branch: <branch-name>
Tests: <pass/fail count>
```

---

## Common Commands

```bash
# List all worktrees
git worktree list

# Create new worktree
git worktree add <path> -b <branch>

# Remove worktree
git worktree remove <path>

# Clean up deleted worktree info
git worktree prune

# Check if ignored
git check-ignore <path>
```

---

## Output Format

```markdown
## Git Worktree Created

**Location:** `<full-path>`
**Branch:** `<branch-name>`
**Setup:** <npm install / etc.>
**Tests:** <count> passing

### What was done
1. Directory selected: <path>
2. Safety verified: git check-ignore ✅
3. Worktree created: git worktree add
4. Dependencies installed
5. Baseline tests verified

Ready for development!
```

---

## Common Mistakes

### ❌ Skipping ignore verification
**Consequence:** Worktree might be accidentally committed

**Correct:** Always verify with `git check-ignore` first

### ❌ Assuming directory location
**Consequence:** Inconsistent structure, hard to manage

**Correct:** Follow priority order or ask user

### ❌ Continuing with failing tests
**Consequence:** Development on broken environment

**Correct:** Fix baseline tests before continuing

---

## Integration

- Use **openspec-sp-git-worktree** skill for the full protocol
- After worktree setup, use **openspec-apply-change** to start implementation
- When done, use **openspec-archive-change** and clean up worktree
