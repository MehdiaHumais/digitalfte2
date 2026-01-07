<!-- Sync Impact Report:
Version change: 1.0.0 (initial version for Personal AI Employee Hackathon)
Added sections: Local-First Architecture, Human-in-the-Loop Safety, Autonomous Operation, Security-First, Modularity
Templates requiring updates: N/A (initial creation)
-->

# Personal AI Employee Hackathon Constitution

## Core Principles

### I. Local-First Architecture
Personal AI Employee systems MUST store data locally using Obsidian as the primary knowledge base and dashboard. All sensitive information MUST remain on the user's device by default, with external APIs used only for necessary integrations. This ensures privacy, availability, and user control over their personal and business data.

### II. Human-in-the-Loop Safety (NON-NEGOTIABLE)
All sensitive actions including payments over $50, communications with new contacts, and irreversible operations MUST require explicit human approval before execution. The system MUST create approval request files in designated folders and wait for human action before proceeding with critical operations.

### III. Autonomous Operation with Watchers
The system MUST operate continuously using lightweight Python watcher scripts that monitor external sources (Gmail, WhatsApp, Bank APIs, file systems) and create actionable files in designated queues. The AI reasoning engine (Claude Code) MUST process these files automatically without requiring manual triggering.

### IV. Security-First Approach
All credential management MUST follow security best practices: use environment variables, never store credentials in plain text, implement audit logging for all actions, and apply rate limiting to prevent abuse. All external integrations MUST include proper authentication and authorization checks.

### V. Modularity through MCP
External system interactions MUST be implemented through Model Context Protocol (MCP) servers that provide specific, limited capabilities. Each MCP server MUST handle a specific domain (email, browser automation, calendar, etc.) and be independently configurable and testable.

### VI. Observability and Audit Trail
Every action performed by the AI system MUST be logged with complete traceability including timestamp, action type, parameters, approval status, and result. All logs MUST be stored in a structured format and retained for a minimum of 90 days for review and compliance purposes.

## Security Requirements

All implementations MUST follow the security architecture outlined in the hackathon documentation including: proper credential management using environment variables or secure credential managers, sandboxing during development with dry-run capabilities, rate limiting for external actions, and comprehensive audit logging. Any system handling financial transactions, personal communications, or sensitive data MUST implement the Human-in-the-Loop pattern for sensitive operations.

## Development Workflow

The development process MUST follow the Spec-Driven Development (SDD) approach with clear separation between specification, planning, and implementation tasks. All features MUST be implemented as Agent Skills to ensure modularity and reusability. The system MUST be developed in three tiers (Bronze: Foundation, Silver: Functional Assistant, Gold: Autonomous Employee) with each tier building upon the previous one.

## Governance

This constitution governs all development and operation of the Personal AI Employee system. All implementations MUST comply with these principles, with violations requiring immediate remediation. Changes to this constitution MUST follow the amendment procedure with proper documentation and impact assessment. All pull requests MUST verify compliance with these principles before merging.

**Version**: 1.0.0 | **Ratified**: 2026-01-07 | **Last Amended**: 2026-01-07