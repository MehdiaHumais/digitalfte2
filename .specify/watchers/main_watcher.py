#!/usr/bin/env python3
"""
Personal AI Employee - Main Watcher Script
Implements the Autonomous Operation principle from the constitution
Monitors external sources and creates actionable files in queues
"""

import os
import time
import json
import logging
from datetime import datetime
from pathlib import Path
import schedule
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

# Configure logging for observability and audit trail
log_dir = Path('./logs')
log_dir.mkdir(parents=True, exist_ok=True)  # Create logs directory if it doesn't exist

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('logs/system.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

class QueueManager:
    """Manages the creation and processing of actionable files in queues"""

    def __init__(self, queue_dir="./queues", approval_threshold=50.00):
        self.queue_dir = Path(queue_dir)
        self.approval_threshold = approval_threshold
        self.approval_queue = self.queue_dir / "approval"
        self.processing_queue = self.queue_dir / "processing"
        self.completed_queue = self.queue_dir / "completed"

        # Create queue directories
        for queue in [self.approval_queue, self.processing_queue, self.completed_queue]:
            queue.mkdir(parents=True, exist_ok=True)

    def create_actionable_file(self, action_type, details, requires_approval=False):
        """Create an actionable file in the appropriate queue"""
        timestamp = datetime.now().isoformat()

        # Create action data
        action_data = {
            "id": f"action_{int(datetime.now().timestamp())}",
            "timestamp": timestamp,
            "action_type": action_type,
            "details": details,
            "requires_approval": requires_approval,
            "status": "pending",
            "parameters": details.get("parameters", {}),
            "result": None,
            "approval_status": "pending" if requires_approval else "not_required"
        }

        # Determine queue based on approval requirement
        if requires_approval:
            queue_path = self.approval_queue
            filename = f"approval_{action_data['id']}.json"
            logger.info(f"Created approval request: {filename}")
        else:
            queue_path = self.processing_queue
            filename = f"action_{action_data['id']}.json"
            logger.info(f"Created actionable file: {filename}")

        # Write the action file
        file_path = queue_path / filename
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(action_data, f, indent=2, ensure_ascii=False)

        logger.info(f"Action file created: {file_path}")
        return file_path

class ExternalSourceMonitor:
    """Monitors external sources and creates actionable files"""

    def __init__(self, queue_manager):
        self.queue_manager = queue_manager
        self.last_check_times = {}

    def monitor_gmail(self):
        """Monitor Gmail for new emails requiring action"""
        # This is a placeholder - in a real implementation, this would connect to Gmail API
        logger.info("Checking Gmail for new messages...")
        # Simulate finding an email that requires action
        # In real implementation, this would use Gmail API to check for new messages

    def monitor_whatsapp(self):
        """Monitor WhatsApp for new messages requiring action"""
        # This is a placeholder - in a real implementation, this would connect to WhatsApp API
        logger.info("Checking WhatsApp for new messages...")
        # Simulate finding a WhatsApp message that requires action

    def monitor_bank_api(self):
        """Monitor bank API for transactions requiring approval"""
        # This is a placeholder - in a real implementation, this would connect to bank API
        logger.info("Checking bank transactions...")

        # Example: Simulate finding a transaction over the approval threshold
        transaction = {
            "amount": 75.50,
            "description": "Online purchase",
            "vendor": "Example Store",
            "timestamp": datetime.now().isoformat()
        }

        if transaction["amount"] > self.queue_manager.approval_threshold:
            # Create approval request for transaction over threshold
            self.queue_manager.create_actionable_file(
                action_type="bank_transaction_approval",
                details={
                    "transaction": transaction,
                    "reason": f"Transaction over approval threshold of ${self.queue_manager.approval_threshold}"
                },
                requires_approval=True
            )

    def monitor_file_system(self):
        """Monitor file system for new actionable files"""
        # This is a placeholder - in a real implementation, this would monitor specific directories
        logger.info("Monitoring file system for new actionable items...")

    def run_all_monitors(self):
        """Run all external source monitors"""
        try:
            self.monitor_gmail()
            self.monitor_whatsapp()
            self.monitor_bank_api()
            self.monitor_file_system()
        except Exception as e:
            logger.error(f"Error in external source monitoring: {e}")

class ApprovalHandler(FileSystemEventHandler):
    """Handles approval files and processes them when approved"""

    def __init__(self, queue_manager):
        self.queue_manager = queue_manager

    def on_created(self, event):
        if event.is_directory:
            return
        if event.src_path.endswith('.json'):
            logger.info(f"New approval file detected: {event.src_path}")
            # In a real implementation, this would process the approval file
            # when a human marks it as approved/rejected

def setup_obsidian_integration():
    """Set up integration with Obsidian vault as required by local-first architecture"""
    obsidian_vault = os.getenv("OBSIDIAN_VAULT_PATH", "./obsidian_vault")
    obsidian_path = Path(obsidian_vault)

    if not obsidian_path.exists():
        logger.warning(f"Obsidian vault not found at {obsidian_path}, creating directory...")
        obsidian_path.mkdir(parents=True, exist_ok=True)

    # Create dashboard note if it doesn't exist
    dashboard_note = obsidian_path / os.getenv("OBSIDIAN_DASHBOARD_NOTE", "dashboard.md")
    if not dashboard_note.exists():
        with open(dashboard_note, 'w', encoding='utf-8') as f:
            f.write(f"""# Personal AI Employee Dashboard
Created: {datetime.now().isoformat()}

## System Status
- Last Update: {datetime.now().isoformat()}
- Active Monitors: Gmail, WhatsApp, Bank API
- Queue Status: Active

## Recent Actions
- None yet
""")
        logger.info(f"Created Obsidian dashboard: {dashboard_note}")

def main():
    """Main function to start the Personal AI Employee watcher system"""
    logger.info("Starting Personal AI Employee Watcher System...")
    logger.info("Constitution compliance: Local-First, Human-in-the-Loop, Security-First")

    # Initialize queue manager
    approval_threshold = float(os.getenv("APPROVAL_THRESHOLD", "50.00"))
    queue_manager = QueueManager(
        queue_dir=os.getenv("QUEUE_DIR", "./queues"),
        approval_threshold=approval_threshold
    )

    # Set up Obsidian integration (local-first architecture)
    setup_obsidian_integration()

    # Initialize external source monitor
    monitor = ExternalSourceMonitor(queue_manager)

    # Schedule tasks
    check_interval = int(os.getenv("WATCHER_POLL_INTERVAL", "30"))
    schedule.every(check_interval).seconds.do(monitor.run_all_monitors)

    # Log system startup
    logger.info(f"Personal AI Employee system initialized")
    logger.info(f"Approval threshold: ${approval_threshold}")
    logger.info(f"Queue directory: {queue_manager.queue_dir}")
    logger.info(f"Polling interval: {check_interval} seconds")
    logger.info("System running... Press Ctrl+C to stop")

    # Initial run
    monitor.run_all_monitors()

    # Continuous monitoring loop
    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        logger.info("System shutdown requested by user")
        logger.info("Personal AI Employee system stopped")

if __name__ == "__main__":
    main()