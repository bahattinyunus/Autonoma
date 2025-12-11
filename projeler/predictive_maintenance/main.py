
import random
import time
import sys
import os

# Add AI Orchestrator src to path to reuse meta_core
# In a real deployed python package structure this would be cleaner,
# but for this repo structure, we append the relative path.
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'ai_orchestrator', 'src'))

from meta_core import Agent

def generate_sensor_data(cycle_count):
    """
    Simüle edilmiş sensör verisi üretir.
    Döngü sayısı arttıkça titreşim ve sıcaklık artar, verimlilik düşer.
    """
    base_vibration = 0.5 + (cycle_count * 0.005) # Slightly faster degradation for demo
    base_temp = 40 + (cycle_count * 0.2)
    
    noise = random.uniform(-0.1, 0.1)
    
    return {
        "cycle": cycle_count,
        "vibration": round(base_vibration + noise, 2),
        "temperature": round(base_temp + noise, 1)
    }

def analyze_health(data):
    """
    Basit bir kural tabanlı tahminleyici.
    """
    score = 100
    
    if data["vibration"] > 2.0:
        score -= 40
    elif data["vibration"] > 1.0:
        score -= 10
        
    if data["temperature"] > 80:
        score -= 50
    elif data["temperature"] > 60:
        score -= 20
        
    return max(0, score)


class MaintenanceBot(Agent):
    def __init__(self, name, role):
        super().__init__(name, role)
        self.cycle = 0
        self.machine_running = True

    def handle_command(self, cmd):
        if cmd['action'] == 'OPTIMIZE':
            self.log("Optimize komutu alındı. Titreşim parametreleri yeniden kalibre ediliyor...", "INFO")
            time.sleep(1)
            # "Fix" the machine by resetting cycle or reducing diff
            self.cycle = max(0, self.cycle - 50) 
            self.log("Kalibrasyon tamamlandı. Makine ömrü uzatıldı.", "SUCCESS")
        
        if cmd['action'] == 'RESET':
            self.log("Sistem ACİL Resetlendi.", "WARNING")
            self.cycle = 0
            self.machine_running = True

    def monitor(self):
        self.log("Sensör izleme başlatıldı.", "INFO")
        
        while True:
            # Always listen for commands first
            self.check_inbox()

            if not self.machine_running:
                time.sleep(1)
                continue

            self.cycle += 5
            sens_data = generate_sensor_data(self.cycle)
            health_score = analyze_health(sens_data)
            
            # Reduce log noise: Only log significant events or periodic updates
            if self.cycle % 50 == 0:
                 self.log(f"Makine Durumu: Sağlık %{health_score} | T:{sens_data['temperature']}C V:{sens_data['vibration']}g", "DEBUG")
            
            if health_score < 80 and health_score >= 40:
                 if random.random() > 0.8:
                    self.log(f"UYARI: Titreşim limitin üzerinde ({sens_data['vibration']}g).", "WARNING")

            if health_score < 40:
                self.log(f"KRİTİK ARIZA TAHMİNİ! Sağlık %{health_score} seviyesine düştü.", "ERROR")
                self.log(f"OTONOM EYLEM: {self.cycle+20}. döngü için acil bakım emri #WO-{random.randint(1000,9999)} oluşturuldu.", "SUCCESS")
                self.machine_running = False
            
            # Important: Use self.think to create a small delay and allow CPU breathing
            # But here we just sleep to simulate real-time
            time.sleep(0.5) 


def predictive_maintenance_simulation():
    bot = MaintenanceBot("Sentinell", "BAKIM_AI")
    bot.log("Sisteme bağlandı. Tahmin modeli yükleniyor...", "INFO")
    time.sleep(1)
    bot.monitor()

if __name__ == "__main__":
    predictive_maintenance_simulation()
