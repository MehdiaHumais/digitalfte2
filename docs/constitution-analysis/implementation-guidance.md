# Implementation Guidance Checklist

## Pre-Implementation Checklist

### Before Starting Any Feature Development
- [ ] Review the Personal AI Employee Hackathon constitution
- [ ] Identify which constitutional principles apply to your feature
- [ ] Understand the non-negotiable requirements (Human-in-the-Loop Safety, etc.)
- [ ] Ensure your development environment follows security-first approach
- [ ] Verify Obsidian vault is set up for local-first architecture

### Architecture Planning
- [ ] Plan for local-first data storage using Obsidian
- [ ] Design human-in-the-loop approval workflows for sensitive operations
- [ ] Plan Python watcher scripts for autonomous operation
- [ ] Design MCP server interactions for external systems
- [ ] Plan comprehensive audit logging for all actions

## Implementation Requirements by Principle

### For Local-First Architecture (FR-001)
- [ ] All sensitive data stored in Obsidian vault by default
- [ ] External API calls are limited to necessary integrations only
- [ ] User maintains control over personal and business data
- [ ] No sensitive data stored in external systems by default

### For Human-in-the-Loop Safety (FR-002) - CRITICAL
- [ ] Operations over $50 trigger approval request file creation
- [ ] Approval request files stored in designated folders
- [ ] System waits for human action before proceeding with critical operations
- [ ] New contact communications require approval
- [ ] Irreversible operations require approval

### For Autonomous Operation (FR-003)
- [ ] Python watcher scripts monitor relevant external sources
- [ ] Watchers create actionable files in designated queues
- [ ] Claude Code processes files automatically without manual triggering
- [ ] Watchers operate continuously

### For Security-First Approach (FR-004) - CRITICAL
- [ ] All credentials stored in environment variables
- [ ] No credentials in plain text or code
- [ ] Audit logging implemented for all actions
- [ ] Rate limiting applied to prevent abuse
- [ ] Authentication and authorization checks in place

### For Modularity through MCP (FR-005)
- [ ] External interactions use MCP servers
- [ ] Each MCP server handles a specific domain
- [ ] MCP servers are independently configurable
- [ ] MCP servers are independently testable

### For Observability and Audit Trail (FR-006) - CRITICAL
- [ ] Every action logged with timestamp, type, parameters, approval status, and result
- [ ] Logs stored in structured format
- [ ] Logs retained for minimum 90 days
- [ ] Complete traceability maintained

### For Spec-Driven Development (FR-007)
- [ ] Complete specification before planning
- [ ] Complete planning before implementation
- [ ] Clear separation maintained between phases

### For Agent Skills Implementation (FR-008)
- [ ] Features implemented as modular Agent Skills
- [ ] Skills are reusable across contexts
- [ ] Skills are independently testable

## Implementation Patterns

### Human Approval Pattern
```
1. Detect sensitive operation (>$50, new contact, irreversible)
2. Create approval request file in /Pending_Approval/
3. Wait for file to be moved to /Approved/ or /Rejected/
4. Execute operation only if approved
5. Log the result
```

### Watcher Pattern
```
1. Initialize Python watcher for external source
2. Check for updates at regular intervals
3. Create actionable file in /Needs_Action/ when update detected
4. Claude Code processes the actionable file
5. Move to appropriate completion folder
```

### MCP Integration Pattern
```
1. Identify external system interaction needed
2. Route through appropriate MCP server
3. Validate response from MCP server
4. Continue with internal processing
5. Log MCP interaction for audit trail
```

## Testing Requirements

### Before Code Review
- [ ] All constitutional requirements implemented and verified
- [ ] Non-negotiable principles properly enforced
- [ ] Audit logs contain required information
- [ ] Human approval workflows tested for sensitive operations
- [ ] MCP server integrations validated

### For Critical Requirements
- [ ] Human-in-the-Loop safety tested with operations over $50
- [ ] Local-first architecture verified with data storage tests
- [ ] Security-first approach validated with credential management tests
- [ ] Complete audit trail verified with logging tests

## Code Review Checklist

### Constitutional Compliance
- [ ] Reviewer has verified compliance with all applicable principles
- [ ] Non-negotiable principles are properly implemented
- [ ] No shortcuts taken on security requirements
- [ ] All test requirements met

### Quality Gates
- [ ] Implementation follows specified patterns
- [ ] No direct external API calls bypassing MCP
- [ ] No credentials in code or configuration files
- [ ] Proper error handling for all constitutional requirements

## Post-Implementation Verification

### Before Deployment
- [ ] Run constitution compliance checklist against implementation
- [ ] Verify all critical requirements are met
- [ ] Confirm audit logs are properly structured and accessible
- [ ] Validate human approval workflows function correctly
- [ ] Test MCP server integrations

### Documentation Requirements
- [ ] Update architecture documentation with new components
- [ ] Document any deviations from standard patterns
- [ ] Update compliance analysis for the feature
- [ ] Record any approved exceptions to constitutional requirements

## Troubleshooting Common Issues

### Issue: Human Approval Not Working
- Check: Approval request files being created properly
- Check: File paths for approval queues are correct
- Check: System is waiting for human action before proceeding

### Issue: Data Not Stored Locally
- Check: Obsidian vault configuration
- Check: No external storage used by default
- Check: Sensitive data properly identified and protected

### Issue: Audit Logs Missing Information
- Check: All required fields (timestamp, type, params, etc.) are logged
- Check: Log format is structured correctly
- Check: Retention policy is implemented

## Escalation Process

### For Constitutional Violations
1. Stop implementation immediately
2. Document the specific violation
3. Consult with architect or project lead
4. Do not proceed until violation is resolved
5. Update documentation to prevent recurrence

### For Implementation Challenges
1. Document the specific challenge
2. Propose alternative solutions that maintain constitutional compliance
3. Get approval from architect before implementing alternatives
4. Update documentation with approved deviations