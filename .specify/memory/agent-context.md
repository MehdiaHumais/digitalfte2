# Agent Context: Constitution Analysis

## Key Technologies Identified
- Python 3.13+ for watcher scripts
- Obsidian for knowledge base and documentation
- Claude Code for reasoning engine
- Model Context Protocol (MCP) servers for external integrations
- JSON for structured data storage
- Markdown for documentation

## Constitutional Requirements
- Local-First Architecture: All sensitive data stored locally
- Human-in-the-Loop Safety: Approval required for operations over $50
- Autonomous Operation: Python watcher scripts for continuous monitoring
- Security-First Approach: Environment variables for credentials, audit logging
- MCP Integration: External interactions via Model Context Protocol
- Observability: Complete audit trails with traceability

## Implementation Patterns
- Spec-Driven Development (SDD) approach
- Agent Skills for modularity and reusability
- File-based approval workflows
- Structured logging with required fields