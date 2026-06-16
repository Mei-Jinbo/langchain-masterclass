# ADR 0001: Use A Layered Agent Architecture

## Status

Accepted

## Context

The final project started as a small CLI Agent. As advanced features were added, responsibilities expanded to routing, approvals, evaluation, health checks, context budgeting, and reliability budgets.

Without explicit layers, these concerns would drift into `agent.py` and make the project harder to test.

## Decision

Use a layered architecture:

- Interface: command line entry points.
- Orchestration: Agent creation, routing, workflow coordination.
- Capability: tools, retrieval, evaluation, context shaping.
- Policy: approvals, permissions, budget and execution rules.
- Infrastructure: configuration, health checks, event logs, data files.

## Consequences

- The project has more files, but each file has a smaller purpose.
- Most architecture rules can be tested without calling an LLM.
- Future UI or API layers can reuse the same orchestration and policy modules.
