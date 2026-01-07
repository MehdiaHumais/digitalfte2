A Personal AI Employee that works autonomously using Claude Code as the reasoning engine, implementing all 
constitutional requirements for local-first architecture, human-in-the-loop safety, and complete audit trails.

  ## Live System Output

  2026-01-07 15:24:29,189 - INFO - Starting Personal AI Employee Watcher System...
  2026-01-07 15:24:29,190 - INFO - Constitution compliance: Local-First, Human-in-the-Loop, Security-First   
  2026-01-07 15:24:29,195 - WARNING - Obsidian vault not found at obsidian_vault, creating directory...      
  2026-01-07 15:24:29,198 - INFO - Created Obsidian dashboard: obsidian_vault\dashboard.md
  2026-01-07 15:24:29,204 - INFO - Personal AI Employee system initialized
  2026-01-07 15:24:29,207 - INFO - Approval threshold: $50.0
  2026-01-07 15:24:29,208 - INFO - Queue directory: queues
  2026-01-07 15:24:29,210 - INFO - Polling interval: 30 seconds
  2026-01-07 15:24:29,211 - INFO - System running... Press Ctrl+C to stop
  2026-01-07 15:24:29,212 - INFO - Checking Gmail for new messages...
  2026-01-07 15:24:29,213 - INFO - Checking WhatsApp for new messages...
  2026-01-07 15:24:29,216 - INFO - Checking bank transactions...
  2026-01-07 15:24:29,217 - INFO - Created approval request: approval_action_1767781469.json
  2026-01-07 15:24:29,219 - INFO - Action file created: queues\approval\approval_action_1767781469.json      
  2026-01-07 15:24:29,222 - INFO - Monitoring file system for new actionable items...
  2026-01-07 15:24:59,299 - INFO - Checking Gmail for new messages...
  2026-01-07 15:24:59,300 - INFO - Checking WhatsApp for new messages...
  2026-01-07 15:24:59,302 - INFO - Checking bank transactions...
  2026-01-07 15:24:59,305 - INFO - Action file created: queues\approval\approval_action_1767781499.json      
  2026-01-07 15:24:59,305 - INFO - Monitoring file system for new actionable items...
  2026-01-07 15:25:29,344 - INFO - Checking Gmail for new messages...
  2026-01-07 15:25:29,347 - INFO - Checking WhatsApp for new messages...
  2026-01-07 15:25:29,348 - INFO - Checking bank transactions...
  2026-01-07 15:25:29,349 - INFO - Created approval request: approval_action_1767781529.json
  2026-01-07 15:25:29,362 - INFO - Action file created: queues\approval\approval_action_1767781529.json      
  2026-01-07 15:25:29,365 - INFO - Monitoring file system for new actionable items...

  ## Architecture

  ┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
  │   External      │    │   Perception     │    │   Reasoning     │
  │   Sources       │───▶│   Layer          │───▶│   Layer         │
  │ (Gmail,        │    │ (Python Watchers)│    │ (Claude Code)   │
  │ WhatsApp,       │    │ - Monitors       │    │ - Processes     │
  │ Bank APIs)      │    │ - Creates queues │    │ - Decides       │
  └─────────────────┘    └──────────────────┘    └─────────────────┘
                                                        │
                                                        ▼
  ┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
  │   Human-in-     │    │   Action         │    │   Audit Trail   │
  │   the-Loop      │◀───│   Layer          │◀───│   & Storage     │
  │   Approval      │    │ (Execute Actions)│    │ (Logs, Queues)  │
  │ (Files in       │    │ - Executes       │    │ - Logs all      │
  │  queues/)       │    │   approval)      │    │   actions       │
  └─────────────────┘    └──────────────────┘    └─────────────────┘

  The system operates in a continuous loop:
  1. **Perception**: Python watchers monitor external sources every 30 seconds
  2. **Action Creation**: Creates actionable files in queues when tasks are detected
  3. **Human Approval**: Files over $50 threshold go to approval queue
  4. **Reasoning**: Claude Code processes approved actions
  5. **Execution**: Actions are executed with full audit logging

  ## Setup Instructions

  1. **Clone the repository:**
     ```bash
     git clone <your-repo-url>
     cd <your-repo-name>

  2. Install Python dependencies:
  pip install -r requirements.txt
  3. Set up environment:
  # Copy environment template
  cp .env.example .env
  # Edit .env with your API keys
  4. Run the system:
  python watchers/main_watcher.py

  Project Structure

  ├── watchers/                 # Python watcher scripts (Perception Layer)
  │   └── main_watcher.py       # Main monitoring system
  ├── mcp-servers/             # MCP server implementations (Future)
  ├── config/                  # Configuration files
  │   ├── constitution.md      # Core constitutional principles
  │   └── spec.md             # System specification
  ├── vault-template/          # Obsidian vault structure
  │   ├── queues/             # Action queues
  │   ├── logs/               # System logs
  │   └── approval/           # Approval requests
  ├── .env.example            # Environment variables template
  └── README.md              # This file

  Constitutional Compliance

  ✅ Local-First Architecture: Data stored locally in Obsidian vault
  ✅ Human-in-the-Loop Safety: Operations over $50 require approval
  ✅ Autonomous Operation: Continuous monitoring with Python watchers
  ✅ Security-First: Environment variables, audit logging
  ✅ Observability: Complete action logging and audit trails
  ✅ Modularity: MCP-ready architecture for external integrations

  License

  This project is licensed under the MIT License - see the LICENSE file for details.
  EOF


