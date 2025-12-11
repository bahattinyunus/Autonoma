
import time
import random

class AutonomaAgent:
    def __init__(self, name, role):
        self.name = name
        self.role = role

    def report(self, message):
        print(f"[{self.role}] {self.name}: {message}")
        time.sleep(0.5)

class Planner(AutonomaAgent):
    def plan(self, goal):
        self.report(f"Analiz ediliyor: '{goal}'")
        steps = ["Veri Toplama", "Model Eğitimi", "API Entegrasyonu"]
        self.report(f"Plan oluşturuldu: {steps}")
        return steps

class Coder(AutonomaAgent):
    def execute(self, step):
        self.report(f"Kod yazılıyor: {step}...")
        time.sleep(1)
        if random.random() > 0.8:
            self.report("⚠️ Hata: Syntax Error tespit edildi.")
            return False
        self.report("✅ Kod derlendi ve test edildi.")
        return True

class Reviewer(AutonomaAgent):
    def review(self, step):
        self.report(f"Gözden geçiriliyor: {step}")
        if random.random() > 0.9:
            self.report("❌ Güvenlik açığı bulundu! Geri gönderiliyor.")
            return False
        self.report("✨ Mükemmel. Onaylandı.")
        return True

def main():
    print("--- Autonoma AI Orchestration System v1.0 ---")
    print("Sistem başlatılıyor...\n")

    orchestrator = Planner("Atlas", "MİMAR")
    coder = Coder("Neo", "GELİŞTİRİCİ")
    reviewer = Reviewer("Trinity", "DENETLEYİCİ")

    goal = "Otonom Borsa Alım-Satım Botu"
    plan = orchestrator.plan(goal)

    for step in plan:
        print(f"\n>> Yürütülen Adım: {step}")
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
                    coder.report("Düzeltme yapılıyor...")
            else:
                coder.report("Hata ayıklanıyor...")
        
        if not success:
            print(f"\n☢️ KRİTİK HATA: {step} tamamlanamadı. İşlem durduruldu.")
            return

    print("\n🚀 PROJE TAMAMLANDI. Sistem deploy ediliyor.")

if __name__ == "__main__":
    main()
