import json
import time
import requests
import uuid
from datetime import datetime



# Configuration
DASHBOARD_API_URL = "http://localhost:8000/api/log"
DASHBOARD_CMD_URL = "http://localhost:8000/api/commands"

class AutonomaEvent:
    """Standard event structure for the ecosystem."""
    def __init__(self, source, type, payload, level="INFO"):
        self.id = str(uuid.uuid4())
        self.timestamp = datetime.now().isoformat()
        self.source = source
        self.type = type # 'LOG', 'METRIC', 'STATUS'
        self.payload = payload
        self.level = level

    def to_dict(self):
        return {
            "id": self.id,
            "timestamp": self.timestamp,
            "source": self.source,
            "type": self.type,
            "payload": self.payload,
            "level": self.level
        }


class EventBroadcaster:
    """Handles communication with the central nervous system (Dashboard)."""
    @staticmethod
    def broadcast(event: AutonomaEvent):
        try:
            requests.post(DASHBOARD_API_URL, json=event.to_dict(), timeout=0.1)
        except:
            print(f"[{event.timestamp}] ({event.source}) {event.payload} (Offline Mode)")

    @staticmethod
    def fetch_commands(agent_id):
        try:
            resp = requests.get(f"{DASHBOARD_CMD_URL}?agent_id={agent_id}", timeout=0.1)
            if resp.status_code == 200:
                return resp.json()
        except:
            pass
        return []

class Agent:
    """Base class for all Autonoma-Agents."""
    def __init__(self, name, role):
        self.name = name
        self.role = role
        self.memory = []
        # Unique ID for the system to target this agent
        self.system_id = f"{role}_{name}" # e.g. BAKIM_AI_Sentinell
    
    def log(self, message, level="INFO"):
        event = AutonomaEvent(
            source=self.system_id,
            type="LOG",
            payload=message,
            level=level
        )
        self.memory.append(event)
        EventBroadcaster.broadcast(event)

    def check_inbox(self):
        """Polls for new commands."""
        cmds = EventBroadcaster.fetch_commands(self.system_id)
        for cmd in cmds:
            self.log(f"Komut alındı: {cmd['action']}", "DEBUG")
            self.handle_command(cmd)

    def handle_command(self, cmd):
        """Override this in subclasses."""
        pass

    def think(self, context):
        self.check_inbox()
        # self.log(f"Thinking about: {context}...", "DEBUG") 
        time.sleep(0.5) 

