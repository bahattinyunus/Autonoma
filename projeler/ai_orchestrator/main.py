
import sys
import os
import time
import random

# Add src to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from meta_core import Agent

class Planner(Agent):
    def plan(self, goal):
        self.log(f"Hedef analiz ediliyor: '{goal}'", "INFO")
        self.think("Strateji Geliştiriliyor")
        steps = ["Veri Toplama", "Model Eğitimi", "API Entegrasyonu"]
        self.log(f"Plan oluşturuldu: {len(steps)} adım.", "SUCCESS")
        return steps

class Coder(Agent):
    def execute(self, step):
        self.log(f"Kod yazılıyor: {step}...", "INFO")
        time.sleep(1.5)
        if random.random() > 0.8:
            self.log(f"Hata: {step} sırasında Syntax Error.", "ERROR")
            return False
        self.log(f"Kod derlendi ve test edildi: {step}", "SUCCESS")
        return True

class Reviewer(Agent):
    def review(self, step):
        self.log(f"Gözden geçiriliyor: {step}", "INFO")
        time.sleep(1.0)
        if random.random() > 0.9:
            self.log("Güvenlik açığı bulundu! Reddedildi.", "WARNING")
            return False
        self.log("Onaylandı. Kalite kontrol başarılı.", "SUCCESS")
        return True

def main():
    print("--- Meta Engineering AI Orchestration System v2.0 (Connected) ---")
    
    # Initialize Agents
    orchestrator = Planner("Atlas", "MİMAR")
    coder = Coder("Neo", "GELİŞTİRİCİ")
    reviewer = Reviewer("Trinity", "DENETLEYİCİ")

    # Broadcast init
    orchestrator.log("Sistem başlatıldı. Bağlantılar kontrol ediliyor...", "INFO")
    time.sleep(2)

    goal = "Otonom Borsa Alım-Satım Botu"
    plan = orchestrator.plan(goal)

    for step in plan:
        success = False
        attempts = 0
        
        while not success and attempts < 3:
            attempts += 1
            code_ok = coder.execute(step)
            if code_ok:
                review_ok = reviewer.review(step)
                if review_ok:
                    success = True
                else:
                    coder.log("Düzeltme yapılıyor...", "INFO")
            else:
                coder.log("Hata ayıklanıyor...", "DEBUG")
        
        if not success:
            orchestrator.log(f"KRİTİK HATA: {step} tamamlanamadı.", "ERROR")
            return

    orchestrator.log("PROJE TAMAMLANDI. Sistem deploy ediliyor.", "SUCCESS")

if __name__ == "__main__":
    main()
