# Constitution Reference Materials

## Personal AI Employee Hackathon Constitution - Core Principles

### I. Local-First Architecture
**Requirement (FR-001)**: Personal AI Employee systems MUST store data locally using Obsidian as the primary knowledge base and dashboard. All sensitive information MUST remain on the user's device by default, with external APIs used only for necessary integrations. This ensures privacy, availability, and user control over their personal and business data.

**Implementation Guidelines**:
- Use Obsidian as the primary knowledge base
- Store sensitive data locally by default
- Use external APIs only when necessary
- Ensure user control over data

### II. Human-in-the-Loop Safety (NON-NEGOTIABLE)
**Requirement (FR-002)**: All sensitive actions including payments over $50, communications with new contacts, and irreversible operations MUST require explicit human approval before execution. The system MUST create approval request files in designated folders and wait for human action before proceeding with critical operations.

**Implementation Guidelines**:
- Operations over $50 require human approval
- New contact communications require approval
- Irreversible operations require approval
- Create approval request files in designated folders
- Wait for human action before proceeding

### III. Autonomous Operation with Watchers
**Requirement (FR-003)**: The system MUST operate continuously using lightweight Python watcher scripts that monitor external sources (Gmail, WhatsApp, Bank APIs, file systems) and create actionable files in designated queues. The AI reasoning engine (Claude Code) MUST process these files automatically without requiring manual triggering.

**Implementation Guidelines**:
- Use lightweight Python watcher scripts
- Monitor external sources continuously
- Create actionable files in designated queues
- Process files automatically without manual triggering

### IV. Security-First Approach
**Requirement (FR-004)**: All credential management MUST follow security best practices: use environment variables, never store credentials in plain text, implement audit logging for all actions, and apply rate limiting to prevent abuse. All external integrations MUST include proper authentication and authorization checks.

**Implementation Guidelines**:
- Use environment variables for credentials
- Never store credentials in plain text
- Implement audit logging for all actions
- Apply rate limiting
- Include authentication/authorization checks

### V. Modularity through MCP
**Requirement (FR-005)**: External system interactions MUST be implemented through Model Context Protocol (MCP) servers that provide specific, limited capabilities. Each MCP server MUST handle a specific domain (email, browser automation, calendar, etc.) and be independently configurable and testable.

**Implementation Guidelines**:
- Use MCP servers for external interactions
- Each server handles specific domain
- Servers must be independently configurable
- Servers must be independently testable

### VI. Observability and Audit Trail
**Requirement (FR-006)**: Every action performed by the AI system MUST be logged with complete traceability including timestamp, action type, parameters, approval status, and result. All logs MUST be stored in a structured format and retained for a minimum of 90 days for review and compliance purposes.

**Implementation Guidelines**:
- Log every action with complete traceability
- Include timestamp, action type, parameters, approval status, and result
- Store logs in structured format
- Retain logs for minimum 90 days

### VII. Spec-Driven Development
**Requirement (FR-007)**: The development process MUST follow the Spec-Driven Development (SDD) approach with clear separation between specification, planning, and implementation tasks.

**Implementation Guidelines**:
- Follow SDD approach
- Clear separation of spec, plan, and implementation
- Specification before planning before implementation

### VIII. Agent Skills Implementation
**Requirement (FR-008)**: All features MUST be implemented as Agent Skills to ensure modularity and reusability.

**Implementation Guidelines**:
- Implement features as Agent Skills
- Ensure modularity and reusability
- Skills must be independently testable

## Functional Requirements Summary
- **FR-001**: Local-first architecture implementation
- **FR-002**: Human-in-the-loop safety enforcement
- **FR-003**: Autonomous operation with watchers
- **FR-004**: Security-first approach implementation
- **FR-005**: MCP server integration
- **FR-006**: Complete audit logging
- **FR-007**: SDD approach compliance
- **FR-008**: Agent Skills implementation

## Success Criteria
- **SC-001**: 100% of implemented features comply with the six core constitutional principles
- **SC-002**: All sensitive operations requiring human approval are correctly identified and implemented
- **SC-003**: Audit logs contain complete traceability for all system actions with required fields
- **SC-004**: All external system interactions use MCP servers as required by the constitution
- **SC-005**: Development workflow follows SDD approach with clear separation between specification, planning, and implementation

## Development Tiers
1. **Bronze**: Foundation - Core functionality
2. **Silver**: Functional Assistant - Enhanced capabilities
3. **Gold**: Autonomous Employee - Full automation

## Key Entities
- **Constitution**: Foundational document establishing principles
- **Personal AI Employee System**: The autonomous system to be implemented
- **Implementation Artifacts**: Code, configurations, documentation
- **Compliance Verification**: Process ensuring implementation compliance