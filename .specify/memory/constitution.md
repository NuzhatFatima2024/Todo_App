<!-- SYNC IMPACT REPORT
Version change: N/A (initial version) → 1.0.0
Modified principles: N/A
Added sections: All principles and sections as specified
Removed sections: N/A
Templates requiring updates:
- .specify/templates/plan-template.md ✅ updated
- .specify/templates/spec-template.md ✅ updated
- .specify/templates/tasks-template.md ✅ updated
- .specify/templates/commands/*.md ⚠ pending review
Runtime docs: README.md ⚠ pending review
Follow-up TODOs: None
-->

# The Evolution of Todo – Phase I (In-Memory CLI) Constitution

## Core Principles

### Spec-driven development is mandatory
Specs define behavior; code is a generated artifact. Human writes specs and reviews outputs. AI (Qwen) plans and implements. Simplicity, clarity, and correctness over optimization.

### Agentic Development Workflow
Write /sp.constitution, Write /sp.spec for each feature, Generate /sp.plan, Break into agent tasks, Implement via Qwen, Refine specs until output is correct, No direct code edits allowed.

### Phase I Scope
Add Task (title, description), View Task List (ID, status), Update Task, Delete Task (by ID), Mark Task Complete / Incomplete.

### Technical Standards
Language: Python 3.13+, Environment management: UV, Interface: Console (CLI), Storage: In-memory only, Dependencies: Python standard library only, Clean, modular project structure.

### Constraints
No manual code writing, No persistence (no files, no database), No web or GUI frameworks, No features beyond Phase I.

### Deliverables
GitHub repository containing: CONSTITUTION.md, /specs/ (full spec history), /src/ (generated Python code), README.md (UV setup and usage), CLAUDE.md (AI usage instructions, adapted for Qwen).

## Success Criteria
Console app runs via UV without errors, All 5 basic features function correctly, Code is fully generated from specs, Project can be reproduced using specs alone.

## Focus and Theme
Evolution from simple CLI software toward cloud-native AI systems. Phase I establishes the architectural and spec-driven foundation.

## Governance
All PRs/reviews must verify compliance with spec-driven development principles. Constitution supersedes all other practices. Amendments require documentation and approval. Complexity must be justified.

**Version**: 1.0.0 | **Ratified**: 2025-12-27 | **Last Amended**: 2025-12-27