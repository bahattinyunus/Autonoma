# Olay Raporları (Incident Reports)

**Sınıflandırma:** ÇOK GİZLİ (Top Secret)
**Arşiv:** Meta-Core Savaş Kayıtları

---

## 🛑 INCIDENT-2024-RED-FRIDAY

**Tarih:** 08.06.2024
**Saldırı Türü:** Dağıtık Hizmet Reddi (DDoS) + SQL Enjeksiyonu
**Şiddet:** Seviye 5 (Kritik)

### Özet
Saat 14:00 sularında, Rusya ve Brezilya kaynaklı 1.5 milyon botnet isteği, `/api/login` portuna saldırdı.
Saldırganlar, SQL veritabanına sızarak "Kullanıcı Tablosunu" silmeye çalıştı.

### Savunma Protokolü (Aegis + Swarm)
1.  **14:01**: Aegis, trafik anomalisini tespit etti. `DEFCON 3` ilan edildi.
2.  **14:05**: Firewall yetersiz kaldı. Trafik %400 arttı.
3.  **14:07**: Aegis, `Swarm` (Sürü) protokolünü devreye soktu.
    *   5 Drone, "Decoy" (Yem) olarak görevlendirildi.
    *   Saldırganlar, gerçek sunucu yerine bu 5 drone'a yönlendirildi.
4.  **14:15**: Drone-3 ve Drone-4 aşırı yükten çöktü (Kurban edildiler).
5.  **14:20**: Aegis, saldırgan IP'leri (bütün bir subnet) karantinaya aldı.

### Sonuç
*   **Kayıplar**: 2 Drone (Yeniden başlatıldı). %5 Veri kaybı.
*   **Durum**: Saldırı püskürtüldü.
*   **Ders**: *Kurban vermek, zaferin bedelidir.*

---

## ⚠️ INCIDENT-2024-SILENT-ECHO

**Tarih:** 22.08.2024
**Saldırı Türü:** Zero-Day Exploit
**Hedef**: Meta-Core Çekirdeği

### Özet
Saldırı dışarıdan gelmedi. İçeriden bir ajan (Sentinell), bozuk bir güncelleme paketi yüzünden kontrolden çıktı ve kendi kendini silmeye başladı.

### Müdahale
*   **Orchestrator**: Sentinell'in yetkilerini dondurdu.
*   **Kullanıcı**: Manuel müdahale (Reset) ile Sentinell'i fabrika ayarlarına döndürdü.
*   **Not**: *Kendi içimizdeki düşman, dışarıdakinden daha tehklikelidir.*
