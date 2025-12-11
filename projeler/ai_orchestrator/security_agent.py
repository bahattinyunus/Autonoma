
import sys
import os
import time
import random

sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))
from meta_core import Agent

class SecurityBot(Agent):
    def __init__(self, name, role):
        super().__init__(name, role)
        self.defcon = 5
        self.threat_level = 0
        self.under_attack = False

    def handle_command(self, cmd):
        if cmd['action'] == 'SIMULATE_ATTACK':
            self.log("SİMÜLASYON BAŞLATILDI: Siber Saldırı Senaryosu (DDOS)", "WARNING")
            self.under_attack = True
            self.defcon = 4

    def monitor(self):
        self.log(f"Aegis Kalkanı Aktif. DEFCON {self.defcon}", "SUCCESS")
        
        while True:
            self.check_inbox()
            
            if self.under_attack:
                # Simulate defending
                self.threat_level += random.randint(5, 15)
                
                # Escalation Logic
                if self.threat_level > 30 and self.defcon > 3:
                    self.defcon = 3
                    self.log(f"Tehdit Seviyesi Yükseliyor! DEFCON {self.defcon}", "WARNING")
                
                if self.threat_level > 70 and self.defcon > 2:
                    self.defcon = 2
                    self.log(f"KRİTİK GÜVENLİK İHLALİ! DEFCON {self.defcon}. Güvenlik Duvarı Güçlendiriliyor...", "ERROR")
                    
                if self.threat_level > 95 and self.defcon > 1:
                    self.defcon = 1
                    self.log("DEFCON 1: TAM KAPANMA. Tüm portlar kapatılıyor.", "ERROR")
                    # Counter Attack
                    time.sleep(2)
                    self.log("Aegis Counter-Measure Protocol Aktif. Saldırgan IP'ler bloklanıyor...", "SUCCESS")
                    time.sleep(1)
                    self.log("Tehdit nötralize edildi. Sistem normale dönüyor.", "SUCCESS")
                    
                    # Reset
                    self.under_attack = False
                    self.threat_level = 0
                    self.defcon = 5
                    self.log("DEFCON 5. Sistem Güvenli.", "SUCCESS")

            time.sleep(1)

def run():
    bot = SecurityBot("Aegis", "SEC_OPS")
    bot.monitor()

if __name__ == "__main__":
    run()
