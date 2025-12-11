
import random
import time
import json

class MockAI:
    """
    Gerçek bir LLM yerine geçen, simüle edilmiş AI sınıfı.
    Normalde burası OpenAI/Anthropic API çağrıları içerir.
    """
    def generate_response(self, prompt):
        print(f"\n[AI Düşünüyor]... İstek: {prompt[:50]}...")
        time.sleep(1.5) # Düşünme simülasyonu
        
        if "analiz et" in prompt.lower():
            return json.dumps({
                "durum": "KRITIK",
                "sebep": "Yüksek Sıcaklık ve Basınç Dalgalanması",
                "oneri": "Soğutma sistemi kapasitesini %15 artır."
            })
        elif "kod yaz" in prompt.lower():
            return "def emergency_shutdown():\n    print('Sistem kapatılıyor...')\n    activate_coolant()"
        else:
            return "Anlaşılamadı."

class MetaEngineerOrchestrator:
    def __init__(self):
        self.ai = MockAI()
        self.sensor_data = {"temp": 120, "pressure": 300} # Kritik seviyeler

    def run_system_check(self):
        print("--- META MÜHENDİSLİK SİSTEMİ BAŞLATILIYOR ---")
        print(f"Sensör Verileri: {self.sensor_data}")
        
        # 1. Adım: AI'ya durumu analiz ettir
        prompt = f"Şu sensör verilerini analiz et ve JSON formatında risk raporu ver: {self.sensor_data}"
        analiz_sonucu = self.ai.generate_response(prompt)
        
        try:
            rapor = json.loads(analiz_sonucu)
            print(f"\n[AI RAPORU]\nDurum: {rapor['durum']}\nSebep: {rapor['sebep']}\nÖneri: {rapor['oneri']}")
            
            # 2. Adım: Eğer durum kritikse, AI'ya çözüm kodu yazdır
            if rapor['durum'] == "KRITIK":
                print("\n[UYARI] Kritik durum tespit edildi. Otomatik çözüm üretiliyor...")
                code_prompt = f"Bu sorunu çözmek için Python kodu yaz: {rapor['oneri']}"
                cozum_kodu = self.ai.generate_response(code_prompt)
                
                print(f"\n[AI TARAFINDAN ÜRETİLEN ÇÖZÜM KODU]\n{'-'*30}\n{cozum_kodu}\n{'-'*30}")
                print("Meta-Mühendis onayı bekleniyor... [ONAYLANDI]")
                print("Kod sisteme deploy edildi. Sorun giderildi.")
                
        except json.JSONDecodeError:
            print("AI çıktısı işlenemedi.")

if __name__ == "__main__":
    orchestrator = MetaEngineerOrchestrator()
    orchestrator.run_system_check()
