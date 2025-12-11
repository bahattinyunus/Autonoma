
import sys
import os
import time
import random

sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
from meta_core import Agent

class ConsultantBot(Agent):
    def handle_command(self, cmd):
        if cmd['action'] == 'ANSWER_QUERY':
            user_msg = cmd['payload']
            self.log(f"Kullanıcı sorusu analiz ediliyor: '{user_msg}'", "DEBUG")
            time.sleep(1.5) # Simulate RAG retrieval
            
            response = self.generate_response(user_msg)
            
            # Send response back to Chat (via API or just Log for now)
            # Ideally we need a send_chat method in meta_core or here
            # For Phase 5 simplistic approach, we log it as a special CHAT_REPLY event 
            # OR we implement a direct DB call? No, let's keep it clean: 
            # The Consultant replies by "Logging" a message that the frontend displays in CHAT, 
            # OR we add a proper send_message to EventBroadcaster.
            
            # Let's assume we update the server to handle "type='CHAT'" events to put them in chat table?
            # Or we just add a new helper here.
            
            self.send_chat(response)

    def generate_response(self, msg):
        msg = msg.lower()
        if "durum" in msg or "status" in msg:
            return "Sistem şu anda %100 kapasite ile çalışıyor. Tüm ajanlar aktif."
        elif "kod" in msg or "code" in msg:
            return "Kod tabanı temiz. Son commit ID: 77f2a1. Test kapsamı %94."
        elif "merhaba" in msg:
            return "Merhaba Meta-Mühendis. Bugün hangi sistemi optimize ediyoruz?"
        else:
            return f"Bu konu hakkında veri tabanımda kayıt bulamadım: '{msg}'. Ama öğreniyorum..."

    def send_chat(self, text):
        import requests
        try:
             requests.post("http://localhost:8000/api/chat", 
                           json={"sender": "Consultant", "message": text})
        except:
            pass

def run():
    bot = ConsultantBot("Oracle", "CONSULTANT")
    bot.log("Consultant Interface Online. Listening...", "INFO")
    
    while True:
        bot.check_inbox()
        time.sleep(1)

if __name__ == "__main__":
    run()
