# Business Harness Builder

Business Harness Builder is an Agent Skill for turning a business project into an AI-ready collaboration workspace.

It is designed for consulting projects, research work, whitepapers, product-discovery work, workshops, transformation programs, and cross-team handoffs where the users may not be technical.

## Why This Exists

Most public "harness" projects focus on coding agents, provider configuration, subagents, MCPs, hooks, evaluation pipelines, or repository rules.

Those are useful, but business teams often need something different:

- Where do we start?
- What should AI read first?
- What is the source of truth?
- Which conclusions are evidence-backed?
- What stage are we in?
- What does the next person do?
- How do we avoid losing context across meetings and AI sessions?

This skill builds that missing layer: a business project operating system for humans and AI.

## What It Creates

```text
project-harness/
├── 00_START_HERE.md
├── 01_MASTER_PROMPT.md
├── 02_PROJECT_BRIEF.md
├── 03_SOURCE_OF_TRUTH.md
├── 04_EVIDENCE_LOG.md
├── 05_DECISION_LOG.md
├── 06_STAGE_GATES.md
├── 07_TASK_BOARD.md
├── 08_REVIEW_LOOP.md
├── 09_HANDOFF_NOTE.md
├── 10_source_materials/
├── 20_work_outputs/
├── 30_templates/
├── 40_reviews/
└── 90_archive/
```

## Install

Codex:

```bash
mkdir -p ~/.codex/skills
git clone https://github.com/YOUR_NAME/business-harness-builder.git ~/.codex/skills/business-harness-builder
```

Claude Code:

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/YOUR_NAME/business-harness-builder.git ~/.claude/skills/business-harness-builder
```

Local development:

```bash
ln -s /path/to/business-harness-builder ~/.codex/skills/business-harness-builder
```

## Example Prompts

```text
把这个白皮书项目做成一个 AI-ready harness。
```

```text
帮我把这套咨询资料整理成一个新人可以跟着跑的项目 Harness。
```

```text
为这个产品调研项目生成 00_START_HERE、主提示词、证据链、阶段闸口和交接说明。
```

## Optional Script

Generate a starter harness folder:

```bash
python3 scripts/create_harness_pack.py --name "my-project" --type whitepaper --output ./dist
```

## Positioning

This is not a replacement for technical agent harnesses. It complements them.

- Technical harness: controls how agents run.
- Business harness: controls how project meaning, evidence, decisions, outputs, and handoffs stay coherent.

## License

MIT
