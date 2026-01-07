# Constitution Compliance Checklist Template

## Feature Information
- **Feature Name**: [Enter feature name]
- **Analysis Date**: [Enter date]
- **Analyst**: [Enter name]
- **Constitution Version**: [Enter version]

## Core Principles Compliance

### I. Local-First Architecture (FR-001) - CRITICAL
- [ ] All sensitive data is stored locally using Obsidian as the primary knowledge base
- [ ] External APIs are used only for necessary integrations
- [ ] User maintains control over personal and business data
- [ ] No sensitive data is stored in external/cloud systems by default
- [ ] Obsidian vault structure is properly implemented

### II. Human-in-the-Loop Safety (FR-002) - CRITICAL
- [ ] Operations over $50 require explicit human approval
- [ ] Approval request files are created in designated folders
- [ ] System waits for human action before proceeding with critical operations
- [ ] New contacts require human approval before communication
- [ ] Irreversible operations require human approval

### III. Autonomous Operation with Watchers (FR-003)
- [ ] Lightweight Python watcher scripts are implemented
- [ ] Watchers monitor external sources (Gmail, WhatsApp, Bank APIs, file systems)
- [ ] Actionable files are created in designated queues
- [ ] Claude Code processes files automatically without manual triggering
- [ ] Watchers operate continuously

### IV. Security-First Approach (FR-004) - CRITICAL
- [ ] Credential management uses environment variables
- [ ] Credentials are never stored in plain text
- [ ] Audit logging is implemented for all actions
- [ ] Rate limiting prevents abuse
- [ ] Authentication and authorization checks are in place
- [ ] Development uses dry-run capabilities

### V. Modularity through MCP (FR-005)
- [ ] External system interactions use Model Context Protocol servers
- [ ] Each MCP server handles a specific domain
- [ ] MCP servers are independently configurable
- [ ] MCP servers are independently testable
- [ ] MCP servers provide specific, limited capabilities

### VI. Observability and Audit Trail (FR-006) - CRITICAL
- [ ] Every action is logged with complete traceability
- [ ] Logs include timestamp, action type, parameters, approval status, and result
- [ ] Logs are stored in structured format
- [ ] Logs are retained for minimum 90 days
- [ ] Audit trail is complete and verifiable

### VII. Spec-Driven Development (FR-007)
- [ ] Clear separation between specification, planning, and implementation
- [ ] SDD approach is followed consistently
- [ ] Specifications are complete before implementation

### VIII. Agent Skills Implementation (FR-008)
- [ ] Features are implemented as Agent Skills
- [ ] Agent Skills ensure modularity and reusability
- [ ] Skills are independently testable

## Implementation Verification
- [ ] All marked requirements above are implemented and verified
- [ ] No critical non-compliance issues identified
- [ ] All [NEEDS CLARIFICATION] items resolved
- [ ] Test scenarios validate compliance

## Review
- [ ] Compliance review completed by qualified reviewer
- [ ] All checklist items verified as [X] not just [ ]

## Summary
- **Compliance Status**: [Compliant / Non-compliant / Partial-compliance]
- **Critical Issues**: [List any critical issues that prevent compliance]
- **Overall Assessment**: [Brief summary of compliance status]