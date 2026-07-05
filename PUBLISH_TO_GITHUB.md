# Publish To GitHub

## Option A: Push From Local Git

1. Create a new empty GitHub repository named `business-harness-builder`.
2. Do not add README, license, or gitignore on GitHub because this repo already has them.
3. Run:

```bash
cd /Users/xiangjixiansheng/Downloads/codex/business-harness-builder
git remote add origin https://github.com/YOUR_NAME/business-harness-builder.git
git push -u origin main
```

## Option B: Upload ZIP

1. Open GitHub.
2. Create a new repository named `business-harness-builder`.
3. Upload the contents of this folder.

## Recommended Repository Description

AI-ready business project harness builder for consulting, research, whitepapers, product discovery, workshops, and non-technical team handoffs.

## Recommended Topics

```text
agent-skills
codex-skills
claude-skills
business-harness
harness-engineering
consulting
ai-workflow
context-engineering
project-management
evidence-chain
```

## First Release Note

`v0.1.0` introduces the first public version of Business Harness Builder:

- Agent Skill metadata and workflow.
- Business harness folder spine.
- Source-of-truth, evidence log, decision log, stage gate, task board, review loop, and handoff templates.
- Starter script for generating a project harness folder.
- Market positioning for business and consulting use cases.
