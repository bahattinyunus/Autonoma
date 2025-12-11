
import random
import time

def generate_sensor_data(cycle_count):
    """
    Simüle edilmiş sensör verisi üretir.
    Döngü sayısı arttıkça titreşim ve sıcaklık artar, verimlilik düşer.
    """
    base_vibration = 0.5 + (cycle_count * 0.002)
    base_temp = 40 + (cycle_count * 0.1)
    
    noise = random.uniform(-0.1, 0.1)
    
    return {
        "cycle": cycle_count,
        "vibration": round(base_vibration + noise, 2),
        "temperature": round(base_temp + noise, 1)
    }

def analyze_health(data):
    """
    Basit bir kural tabanlı tahminleyici (Rule-Based Predictor).
    Gerçek dünyada burada eğitilmiş bir ML modeli (RandomForest/LSTM) çalışır.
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

def predictive_maintenance_simulation():
    print("--- PREDICTIVE MAINTENANCE ENGINE STARTED ---")
    print("Makine çalışıyor... Sensörler aktif.\n")
    
    machine_running = True
    cycle = 0
    
    while machine_running:
        cycle += 10
        sens_data = generate_sensor_data(cycle)
        health_score = analyze_health(sens_data)
        
        status = "🟢 NORMAL"
        if health_score < 80: status = "🟡 UYARI"
        if health_score < 40: status = "🔴 KRİTİK"
        
        print(f"Döngü: {sens_data['cycle']} | Titreşim: {sens_data['vibration']}g | Sıcaklık: {sens_data['temperature']}°C | Sağlık: {health_score}% | Durum: {status}")
        
        if health_score < 40:
            print("\n[ALARM] ARIZA TAHMİN EDİLDİ! (%98 Olasılık)")
            print(f"[ACTION] {cycle+50}. döngüye gelmeden bakım için iş emri açıldı #WO-9921")
            machine_running = False
            
        time.sleep(0.1) # Hızlı simülasyon için kısa bekleme

if __name__ == "__main__":
    predictive_maintenance_simulation()
