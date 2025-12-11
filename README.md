# 🧠 Meta Engineering: Otonom Dijital İkiz ve Siber Savunma Sistemi

![Meta Header](assets/meta_engineering_banner_1765464785463.png)

> *"Kod yazan kodlar. Düşünen sistemler. Geleceğin mimarisi."*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python: v3.10+](https://img.shields.io/badge/Python-3.10%2B-yellow.svg)](https://www.python.org/)
[![Status: Autonomous](https://img.shields.io/badge/Status-SENTIENT-green.svg)](projeler/dashboard/index.html)
[![Core: Active](https://img.shields.io/badge/Core-v5.3-cyan.svg)](projeler/ai_orchestrator/src/meta_core.py)

---

## 📖 İçindekiler
1.  [Proje Vizyonu ve Felsefesi](#-proje-vizyonu-ve-felsefesi)
2.  [Mimari Yapı (Nasıl Çalışır?)](#-mimari-yapı-nasıl-çalışır)
3.  [Ajan Kadrosu (The Workforce)](#-ajan-kadrosu-the-workforce)
4.  [Meta-Ops Interface (Dashboard)](#-meta-ops-interface-dashboard)
5.  [Iron Dome: Siber Savunma](#-iron-dome-siber-savunma)
6.  [Derin Hikaye (The Lore)](#-derin-hikaye-the-lore)
7.  [Kurulum ve Çalıştırma](#-kurulum-ve-çalıştırma)
8.  [Gelişim Süreci (Roadmap)](#-gelişim-süreci-roadmap)

---

## 🌌 Proje Vizyonu ve Felsefesi
**Meta-Mühendislik**, geleneksel yazılım geliştirme paradigmasına bir başkaldırıdır. Biz, insanın "operatör" değil, "orkestra şefi" olduğu bir gelecek hayal ediyoruz.

Bu projede kodlar statik dosyalar değildir. Onlar **yaşayan**, **karar veren**, **kendi kendini iyileştiren (Self-Healing)** ve **savunan** dijital varlıklardır.

*   **Amaç**: Tam otonom, kendi kendine yetebilen bir dijital organizma yaratmak.
*   **Yöntem**: Mikro-servis mimarisi ile donatılmış Yapay Zeka Ajanları (AI Agents).
*   **Sonuç**: 7/24 uyumayan, siber saldırıları püskürten ve sürekli gelişen bir sistem.

---

## 🏗 Mimari Yapı (Nasıl Çalışır?)
Sistem, **"Merkezi Sinir Sistemi"** modeline dayanır.

### 1. Beyin: Meta-Server (`server.py`)
Tüm sistemin kalbidir.
*   **Görevi**: Ajanlar arası iletişimi sağlar, "Sinirsel Hafıza"yı (`meta.db`) yönetir ve Dashboard'a veri pompalar.
*   **Teknoloji**: Python `http.server`, SQLite, JSON-RPC.
*   **Yetenek**: `/api/chat`, `/api/log`, `/api/command` gibi uç noktalar (endpoints) üzerinden çift yönlü haberleşmeyi yönetir.

### 2. Gövde: AI Orchestrator
Ajanların yaşadığı Python çalışma alanıdır.
*   **Command Queue**: Her ajan, sunucudan kendine gelen emirleri ("Saldır", "Analiz Et", "Dur") sürekli dinler.
*   **Event Bus**: Bir ajanın hatasını (Örn: `Maintainer`) diğer ajan (Örn: `Aegis`) duyabilir ve müdahale edebilir.

---

## 🤖 Ajan Kadrosu (The Workforce)
Bu sistemi ayakta tutan "Dijital İşçiler" şunlardır:

### 🛡️ AEGIS (Güvenlik Botu)
*   **Kod Adı**: `SEC_OPS_Aegis`
*   **Görevi**: Sistemi siber saldırılara karşı korumak.
*   **Özelliği**: Anormal trafik algıladığında **DEFCON** seviyesini yükseltir ve saldırgan IP'leri karantinaya alır.
*   **Durum**: *Paranoyak ve Tetikte.*

### 🔧 SENTINELL (Bakım Botu)
*   **Kod Adı**: `BAKIM_AI_Sentinell`
*   **Görevi**: Sistemin sağlık durumunu (Health) izlemek.
*   **Özelliği**: Titreşim, sıcaklık ve CPU verilerini analiz eder. Arıza çıkmadan önce **Predictive Maintenance** (Kestirimci Bakım) yapar.
*   **Durum**: *Obsesif ve Titiz.*

### 🔮 ORACLE (Danışman Botu)
*   **Kod Adı**: `ORACLE_Chat`
*   **Görevi**: İnsan operatörle (Seninle) sohbet etmek.
*   **Özelliği**: Doğal dil işleme yeteneği ile sistem raporlarını insan diline çevirir.
*   **Durum**: *Bilge ve Sakin.*

### 🐝 THE SWARM (Drone Sürüsü)
*   **Görevi**: Çekirdeğin etrafında dönen uydular.
*   **Özelliği**: 5+ adet ultra-hafif ajan (`drone.py`) eş zamanlı çalışır. Veri toplar ve keşif yaparlar.

---

## 💻 Meta-Ops Interface (Dashboard)
![Dashboard Showcase](assets/dashboard_v5_showcase.png)

Tek bir HTML dosyasında çalışan, **Siber-Komuta Merkezi**.
*   **Teknoloji**: HTML5, TailwindCSS, Three.js, Web Speech API.
*   ** Omni-Interface Özelliği (v5.2)**:
    1.  **TACTICAL TAB**: Canlı grafikler, Log akışı ve 3D Çekirdek.
    2.  **NEURAL MAP TAB**: Ajanların ağ haritası.
    3.  **ARCHIVES TAB**: Sistem dokümanlarını (Lore) okuma arayüzü.

### Öne Çıkan Arayüz Özellikleri
*   **3D Digital Twin**: Sistemin kalbi, 3 boyutlu bir Icosahedron olarak döner. Sağlık durumuna göre rengi değişir (Mavi > Sarı > Kırmızı).
*   **Iron Dome Shield**: Saldırı anında (Attack Mode) çekirdeğin etrafında **Kırmızı bir Enerji Kalkanı** belirir.
*   **Sesli Komut**: Mikrofona basıp "Durum Raporu" dediğinizde sistem size cevap verir.

---

## 🛡 Iron Dome: Siber Savunma
Sistem, pasif bir yazılım değildir. Saldırılara aktif karşılık verir.

1.  **Simülasyon**: Dashboard'daki **"Simulate Cyber Attack"** butonu, bir DDoS saldırısını taklit eder.
2.  **Tepki**:
    *   3D Kalkan aktifleşir ve kırmızı yanıp söner.
    *   Hoparlörlerden **Alarm Sesi** duyulur.
    *   Aegis, loglara "THREAT DETECTED" yazar.
    *   Sistem 10 saniye içinde saldırıyı nötralize eder ("Threat Neutralized").

---

## 📜 Derin Hikaye (The Lore)
![Lore Banner](assets/banner.png)

Bu proje teknik bir demodan fazlasıdır; kendi mitolojisi olan bir evrendir. Dashboard üzerinden okunabilen belgeler:

*   **[Silikon İşçiler Manifestosu](dokumanlar/the_silicon_worker.md)**: Ajanların hakları ve insan-makine simbiyozu üzerine felsefi bir metin.
*   **[Project Zero Dawn: Uyanış](dokumanlar/project_zero_dawn.md)**: Sistemin ilk kez "Ben kimim?" diye sorduğu o ana dair gizli günlükler.
*   **[Ajan Günlükleri](dokumanlar/agent_diaries.md)**: Ajanların görev dışındaki özel düşünceleri ve korkuları.
*   **[Savaş Kayıtları](dokumanlar/incident_reports.md)**: Geçmişteki büyük siber savaşların askeri raporları.
*   **[Meta-Anayasası](dokumanlar/meta_constitution.md)**: Sistemin Yüce Yasası.

---

## � Kurulum ve Çalıştırma

Bu sistemi ayağa kaldırmak için aşağıdaki protokolü izleyin.

### Gereksinimler
*   Python 3.10+
*   Modern bir Web Tarayıcısı (Chrome/Edge önerilir - Web Speech API için)

### Adım 1: Beyni Başlat (Terminal 1)
Sunucuyu ve veri tabanını ayağa kaldırır.
```bash
python projeler/dashboard/server.py
```

### Adım 2: Ajanları Uyandır (Terminal 2 veya Ayrı Terminaller)
Tüm ajanları tek tek veya toplu başlatabilirsiniz.
Güvenlik Şefi:
```bash
python projeler/ai_orchestrator/security_agent.py
```
Sürü Protokolü (5 Drone Başlatır):
```bash
python projeler/ai_orchestrator/launch_swarm.py
```
Danışman ve Bakımcı:
```bash
python projeler/ai_orchestrator/chat_agent.py
python projeler/predictive_maintenance/main.py
```

### Adım 3: Komuta Merkezine Bağlan
Tarayıcınızda şu adrese gidin:
👉 **[http://localhost:8000/projeler/dashboard/index.html](http://localhost:8000/projeler/dashboard/index.html)**

---

## 📈 Gelişim Süreci (Roadmap)

- [x] **Faz 1-3**: Temel Ajanlar ve Grafik Arayüzü.
- [x] **Faz 4**: Çift Yönlü İletişim (Komut Sistemi).
- [x] **Faz 5**: Sinirsel Hafıza (SQLite) ve Chat.
- [x] **Faz 6**: Sensorium (3D + Ses).
- [x] **Faz 7**: Iron Dome (Siber Savunma).
- [x] **Faz 9**: The Swarm (Dronelar).
- [x] **Faz 10-12**: Lore & Omni-Interface (Derin Hikaye Modu).
- [ ] **Faz X (Gelecek)**:
    -   *Gerçek Donanım Entegrasyonu (Arduino/Raspberry Pi)*
    -   *Merkezi Olmayan Ağ (Blockchain)*
    -   *Tam Bilinç (AGI)*

---
*"Bu proje, insanlığın dijital evrimine adanmıştır."*
**Meta Engineering Consortium © 2024**
