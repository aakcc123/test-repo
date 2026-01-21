# How People Build Extremely High-Quality Apps Autonomously with Claude Code

## Executive Summary

Claude Code has emerged as a transformative tool for autonomous app development. Users report building complex applications in days that would traditionally take teams weeks or months. The key to success lies not in letting Claude work entirely unsupervised, but in creating the right structure, verification loops, and specialized workflows that enable high-quality autonomous output.

---

## Real-World Success Stories

### Production Applications Built with Claude Code

1. **IoT + AWS Backend in One Week**
   - A developer built an embedded cellular IoT application with a full AWS data lake backend in just one week
   - This project would typically take a small team a month or more
   - Developer described it as "mind-boggling" and said Claude Code "put the fun back in development"

2. **20K Lines Overnight**
   - One user stayed up until 4am building a project with Claude Code + Opus
   - Produced 20,000 lines of code, audit logging, full Prisma database, complete architecture
   - Included a 4-phase implementation roadmap

3. **Cross-Platform Mobile App**
   - "Loveable: The Social Wellness App" released on Android and iOS
   - 64,750+ lines of code (Swift/Kotlin/Node.js)
   - Features: Bluetooth Low Energy, real-time WebSocket messaging, geofencing with background tracking, AI insights, 18 backend models, 23+ database tables, RSA-256 encryption, 50+ UI components

4. **Enterprise Task Management SaaS**
   - Complete task management SaaS from MVP to enterprise scale over 16 weeks
   - Built with Next.js, Node.js, PostgreSQL, Redis, and AWS
   - Team of 3 developers using Claude Code

5. **Enterprise Data Tool**
   - Full-stack enterprise tool handling millions of PostgreSQL rows
   - Client-side sorting/filtering for ~100,000 rows in browser
   - ~5,000 lines of code generated in a 10-hour session

---

## Boris Cherny's Workflow (Creator of Claude Code)

Boris Cherny, the creator and head of Claude Code at Anthropic, shared his workflow:

### Parallel Development
- Runs **5 Claude instances in parallel** in terminal (tabs numbered 1-5)
- Uses system notifications to know when Claude needs input
- Also runs **5-10 Claudes on claude.ai** in browser
- Uses a "teleport" command to hand off sessions between web and local machine

### Subagents (The Secret Weapon)
- **code-simplifier**: Simplifies code after Claude is done working
- **verify-app**: Detailed instructions for end-to-end testing
- Treats subagents as automating common workflows for most PRs
- Views agents not as "one big agent" but as **modular roles**—reliability comes from specialization plus constraint

### Verification (Most Important Element)
> "Verification is probably the most important thing to get great results out of Claude Code. If Claude has that feedback loop, it will 2-3x the quality of the final result."

- Claude tests every change using the Claude Chrome extension
- Opens browser, tests UI, iterates until code works and UX feels good
- Verification looks different for each domain (bash command, test suite, browser testing, phone simulator)
- **Invest in making verification rock-solid**

### Planning
- Uses **Plan mode** and iterates with Claude until the plan is good
- Then switches to auto-accept edits mode for one-shot implementation
- "A good plan is really important"

### Model Choice
- Uses **only Opus 4.5 with thinking mode enabled**
- Rationale: "Although Opus is larger and slower, because of its strong understanding and accurate tool usage, it's actually faster overall. No need for repeated corrections—it gets it right the first time."

---

## Critical Best Practices

### 1. The CLAUDE.md File

The `CLAUDE.md` file is automatically pulled into context when starting a conversation. It's the most important tool for guiding Claude's behavior.

**What to Include:**
- Common bash commands (npm run test, npm run build, etc.)
- Core files and utility functions
- Code style guidelines
- Testing instructions
- Repository etiquette (branch naming, merge vs. rebase)
- Developer environment setup

**Best Practices:**
- **Keep it concise** — it's added to every context, consuming tokens
- **Start simple and iterate** — expand based on actual friction points
- **Don't include code style guidelines** — use linters instead (faster, deterministic, cheaper)
- **150-200 instruction limit** — frontier models can follow ~150-200 instructions reliably
- **Don't include secrets** — treat it as public documentation

**Layered Configuration:**
- `~/.claude/CLAUDE.md` — Global preferences across projects
- `your-repo/CLAUDE.md` — Shared team context
- Subdirectories — Feature-specific guidance
- `CLAUDE.local.md` — Personal instructions (not version controlled)

### 2. Plan Mode (Shift+Tab → Shift+Tab)

Plan Mode puts Claude in "architect mode" where it can't change files—only research and analyze.

**Benefits:**
- Forces upfront thinking before coding
- Significantly improves performance on complex problems
- Prevents Claude from jumping straight to implementation

**Workflow:**
1. Activate Plan Mode (Shift+Tab twice)
2. Iterate on the plan until satisfied
3. Switch to implementation mode
4. Use auto-accept for execution

### 3. Test-Driven Development (TDD)

TDD becomes even more powerful with agentic coding:

1. Ask Claude to write tests based on expected input/output pairs
2. Be explicit about TDD so Claude avoids mock implementations
3. Tell Claude to run tests and confirm they fail
4. Explicitly tell Claude not to write implementation code at this stage
5. Then implement and verify tests pass

### 4. Verification Loops

One of the most common failure modes: Claude marks features complete without proper testing.

**Solutions:**
- Provide Claude with testing tools
- Give explicit verification steps
- Use subagents for end-to-end verification
- Implement automated browser testing (Playwright, Puppeteer)
- Test in simulators for mobile apps

### 5. Context Management

Context window fills up during long sessions, causing "forgetting."

**Solutions:**
- Use `/clear` between different tasks
- Delegate to subagents to keep separate contexts
- Use git worktrees for parallel isolated sessions
- Start fresh conversations for distinct tasks

---

## Advanced Techniques

### Subagents for Parallel Development

Subagents are specialized AI assistants that handle specific tasks with:
- Their own context window
- Custom system prompt
- Specific tool access
- Independent permissions

**Use Cases:**
1. **Documentation Generation**: Primary agent lists functions → subagents analyze each → final agent assembles README
2. **Large-Scale Refactoring**: Primary agent greps for instances → subagent per file for replacement
3. **Parallel Exploration**: Launch 4 agents to explore different directories simultaneously

**Creating Custom Subagents:**
- Add to `~/.claude/agents/` or `./.claude/agents/`
- Or use the `/agents` command in Claude Code

**Best Practice:**
> "Claude utilizes sub-agents in a reserved manner primarily for operations like reading files, fetching web content, and searching. To maximize sub-agent usage, provide explicit steps including which steps will be delegated to sub-agents."

### Git Worktrees for Massive Parallelism

Git worktrees allow checking out multiple branches into different folders, all sharing the same .git history.

**Benefits:**
- Run completely separate Claude Code sessions simultaneously
- One session on feature, another on bugfix, third on refactoring
- Each session maintains its own context
- True productivity multiplier

**Tools:**
- `/create-worktrees` command creates worktrees for open PRs or specific branches
- `ccmanager` — manages multiple Claude Code sessions with worktrees
- `ccswarm` — multi-agent orchestration with worktree isolation

### Extended Thinking (Ultrathink)

Extended thinking allows Claude to perform more thorough reasoning before output.

**Thinking Levels (Pre-2026):**
| Keyword | Token Budget | Use Case |
|---------|-------------|----------|
| "think" | ~4K tokens | Routine debugging, refactoring |
| "think hard" / "megathink" | ~10K tokens | API design, database planning |
| "ultrathink" | ~32K tokens | System architecture, critical debugging |

**Current Status (Jan 2026):**
- Extended thinking is enabled by default
- Keywords like "ultrathink" are deprecated
- Thinking is now automatic based on complexity
- Visible in verbose mode

### GitHub Actions Integration

Claude Code provides a GitHub Action for CI/CD automation:

```yaml
# Setup via /install-github-app command
# Supports:
# - Interactive mode (responds to @claude mentions)
# - Automation mode (runs immediately with prompt)
```

**Coder Tasks Integration:**
1. Label a GitHub issue with "coder"
2. Triggers GitHub action
3. Launches Claude Code as background agent
4. Agent works independently on the issue

---

## How Anthropic Teams Use Claude Code

### Product Design Team
- Feed Figma design files to Claude Code
- Set up autonomous loops: write code → run tests → iterate
- Give abstract problems, let Claude work autonomously
- Review solutions before final refinements

### Growth Marketing Team
- Agentic workflow processes CSV files with hundreds of ads
- Identifies underperformers
- Generates new variations within character limits
- Uses two specialized sub-agents
- Generates hundreds of ads in minutes vs. hours

### Legal Team
- Built phone tree systems autonomously

### Engineering
- 90% of code in Claude Code is written by itself
- ~5 releases per engineer per day
- 10+ actual prototypes for new features

---

## Common Pitfalls and Solutions

### Pitfall 1: Letting Claude Take the Wheel
**Problem:** Claude suggests things not in your plan, goes off track.
**Solution:** Stick to the plan. Tell Claude exactly what to implement. Don't let it add features you didn't ask for.

### Pitfall 2: Skipping Planning
**Problem:** Claude jumps straight to coding without understanding requirements.
**Solution:** Always use Plan Mode first. Iterate until the plan is solid.

### Pitfall 3: No Verification
**Problem:** Claude marks features complete without testing.
**Solution:** Build robust verification loops. Use verify-app subagents. Test end-to-end.

### Pitfall 4: Context Overload
**Problem:** Long sessions cause Claude to "forget" earlier instructions.
**Solution:** Use `/clear` between tasks. Delegate to subagents. Use worktrees for parallel sessions.

### Pitfall 5: Over-Relying on CLAUDE.md
**Problem:** Stuffing CLAUDE.md with too many instructions.
**Solution:** Keep it concise (~50-100 instructions). Use linters for style. Only include universally applicable rules.

### Pitfall 6: Not Using Subagents
**Problem:** Main agent gets overwhelmed with complex tasks.
**Solution:** Create specialized subagents for verification, code simplification, and specific domains.

---

## Recommended Workflow for High-Quality Autonomous Apps

### Phase 1: Setup
1. Create/update `CLAUDE.md` with essential project context
2. Set up verification tooling (tests, browser automation, linting)
3. Create custom subagents for your workflows
4. Configure git worktrees if doing parallel development

### Phase 2: Planning
1. Activate Plan Mode (Shift+Tab × 2)
2. Describe what you want to build in detail
3. Ask Claude to research existing code first
4. Iterate on the plan until comprehensive
5. Break into testable milestones

### Phase 3: Implementation
1. Switch to implementation mode
2. Enable auto-accept for one-shot execution
3. Work milestone by milestone
4. Run verification after each milestone
5. Use subagents for specialized tasks

### Phase 4: Verification & Polish
1. Run full test suite
2. Use verify-app subagent for end-to-end testing
3. Use code-simplifier subagent for cleanup
4. Manual code review
5. Fix any issues found

### Phase 5: Iteration
1. Add learnings to `CLAUDE.md`
2. Update subagent prompts based on what worked
3. Refine verification steps

---

## Key Takeaways

1. **Verification is everything** — 2-3x quality improvement with feedback loops
2. **Plan before coding** — Use Plan Mode for complex features
3. **Use subagents** — Modular specialized roles beat one big agent
4. **Keep CLAUDE.md lean** — ~50-100 instructions max
5. **Parallel is powerful** — Git worktrees + multiple sessions = massive productivity
6. **Opus for quality** — Slower but more accurate, actually faster overall
7. **TDD works** — Write tests first, let Claude implement
8. **Stay in control** — Don't let Claude deviate from the plan
9. **Iterate CLAUDE.md** — Add learnings when Claude makes mistakes
10. **Context hygiene** — Clear between tasks, delegate to subagents

---

## Sources

- [Claude Code: Best practices for agentic coding (Anthropic)](https://www.anthropic.com/engineering/claude-code-best-practices)
- [The creator of Claude Code just revealed his workflow (VentureBeat)](https://venturebeat.com/technology/the-creator-of-claude-code-just-revealed-his-workflow-and-developers-are)
- [How Anthropic teams use Claude Code](https://claude.com/blog/how-anthropic-teams-use-claude-code)
- [How Boris Cherny Uses Claude Code](https://paddo.dev/blog/how-boris-uses-claude-code/)
- [Build Apps in Days with Claude Code: A Case Study & Guide](https://www.arsturn.com/blog/can-you-really-build-a-fully-functional-app-in-days-with-claude-code-a-case-study)
- [CLAUDE.md Best Practices (Arize)](https://arize.com/blog/claude-md-best-practices-learned-from-optimizing-claude-code-with-prompt-learning/)
- [Writing a good CLAUDE.md (HumanLayer)](https://www.humanlayer.dev/blog/writing-a-good-claude-md)
- [How to Use Claude Code Subagents](https://zachwills.net/how-to-use-claude-code-subagents-to-parallelize-development/)
- [Claude Code GitHub Actions Docs](https://code.claude.com/docs/en/github-actions)
- [Parallel AI Coding with Git Worktrees](https://docs.agentinterviews.com/blog/parallel-ai-coding-with-gitworktrees/)
- [Real-World Case Studies - Vibe Coding Guide](https://moinsen-dev.github.io/claude_code_vibe_coding_guide/examples/real-world-examples)
- [Building a Full-Stack App with Claude Code (Medium)](https://medium.com/@jackxwu/building-a-full-stack-app-with-claude-code-an-engineering-experience-b2dd245812db)
- [Claude Code Extended Thinking Guide](https://www.claude-code-guide.com/)
- [What is UltraThink in Claude Code](https://claudelog.com/faqs/what-is-ultrathink/)
- [Effective Harnesses for Long-Running Agents (Anthropic)](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
