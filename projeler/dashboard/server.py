from http.server import HTTPServer, SimpleHTTPRequestHandler
import json
from database import NeuralMemory

# Initialize Database
MEMORY = NeuralMemory()
COMMAND_QUEUE = {} # Keep volatile

class DashboardHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        # LOGS
        if self.path == '/api/logs':
            logs = MEMORY.get_logs()
            self.send_response(200)
            self.send_json(logs)
        
        # CHAT
        elif self.path == '/api/chat':
            msgs = MEMORY.get_messages()
            self.send_response(200)
            self.send_json(msgs)


        # DOCS READER
        elif self.path.startswith('/api/docs'):
             try:
                 query = self.path.split('?')[1]
                 filename = query.split('=')[1]
                 # Security check: only allow md files and no parent dir traversal
                 if '..' in filename or not filename.endswith('.md'):
                     raise Exception("Invalid File")
                 
                 filepath = os.path.join(os.getcwd(), 'dokumanlar', filename)
                 
                 if os.path.exists(filepath):
                     with open(filepath, 'r', encoding='utf-8') as f:
                         content = f.read()
                     self.send_response(200)
                     self.send_json({"content": content})
                 else:
                     self.send_response(404)
                     self.end_headers()
             except:
                 self.send_response(400)
                 self.end_headers()

        # COMMANDS

        elif self.path.startswith('/api/commands'):
            try:
                query = self.path.split('?')[1]
                agent_id = query.split('=')[1]
                commands = COMMAND_QUEUE.get(agent_id, [])
                COMMAND_QUEUE[agent_id] = [] 
                self.send_response(200)
                self.send_json(commands)
            except:
                self.send_response(400)
                self.end_headers()
        else:
            try:
                super().do_GET()
            except:
                pass

    def do_POST(self):
        # LOG INGESTION
        if self.path == '/api/log':
            event = self.read_json()
            print(f"[{event['source']}] {event['payload']}")
            MEMORY.add_log(event['source'], event['payload'], event['level'])
            
            self.send_response(200)
            self.send_json({"status": "ok"})
            
        # COMMAND INGESTION
        elif self.path == '/api/command':
            cmd = self.read_json()
            target = cmd.get("target")
            if target:
                if target not in COMMAND_QUEUE: COMMAND_QUEUE[target] = []
                COMMAND_QUEUE[target].append(cmd)
                print(f"CMD -> {target}: {cmd['action']}")
                
            self.send_response(200)
            self.send_json({"status": "queued"})

        # CHAT INGESTION
        elif self.path == '/api/chat':
            msg = self.read_json()
            # { "sender": "User", "message": "Hello" }
            print(f"CHAT: {msg['sender']} says {msg['message']}")
            MEMORY.add_message(msg['sender'], msg['message'])
            
            # Simple Echo/RAG Trigger (If message is from User, queue a Consultant task)
            if msg['sender'] == 'User':
                # For Phase 5 simplistic demo, we can just respond directly or let an agent pick it up
                # Let's queue it for the Consultant Agent
                if 'CONSULTANT' not in COMMAND_QUEUE: COMMAND_QUEUE['CONSULTANT'] = []
                COMMAND_QUEUE['CONSULTANT'].append({
                    "action": "ANSWER_QUERY", 
                    "payload": msg['message']
                })

            self.send_response(200)
            self.send_json({"status": "sent"})

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()

    # -- Helpers --
    def send_json(self, data):
        self.send_header('Content-type', 'application/json')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()
        self.wfile.write(json.dumps(data).encode())

    def read_json(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        return json.loads(post_data.decode('utf-8'))

def run(port=8000):
    server_address = ('', port)
    httpd = HTTPServer(server_address, DashboardHandler)
    print(f"🧠 Autonoma-Nervous System (Persistent) Active on port {port}...")
    httpd.serve_forever()

if __name__ == "__main__":
    run()
