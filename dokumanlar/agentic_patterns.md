# Meta-Mühendislik: İleri Seviye Agent Mimarileri

Bu döküman, Meta-Mühendislik ekosisteminde kullanılan tasarım kalıplarını (design patterns) açıklar.

## 1. Yansıma (Reflection)
AI ajanlarının kendi çıktılarını eleştirebilme yeteneğidir.

**Akış:**
1.  **Üretici (Generator)** bir kod veya metin üretir.
2.  **Yansıtıcı (Reflector)** bu çıktıyı belirli kriterlere (güvenlik, performans) göre inceler.
3.  Eğer hata bulunursa, Üreticiye geri bildirim (feedback) gönderilir.

```python
# Pseudo-Code
code = Coder.write("karekok_fonksiyonu")
feedback = Reviewer.analyze(code)
if not feedback.is_valid:
    code = Coder.fix(code, feedback.comments)
```

## 2. Araç Kullanımı (Tool Use)
Agentların dış dünya ile etkileşime geçmesidir. Bir LLM tek başına matematik yapamaz veya dosya okuyamaz. Ona "tool" vererek yeteneklerini artırırız.

**Meta Core Yaklaşımı:**
Biz araçları `meta_core.py` içinde tanımlarız ve agent'a "Hangi aracı kullanmak istersin?" diye sorarız.
*   `read_file`: Dosya okuma
*   `run_python`: Kod çalıştırma
*   `search_web`: İnternet araması

## 3. Çoklu Ajan İşbirliği (Multi-Agent Collaboration)
Tek bir "Süper Zeka" yerine, uzmanlaşmış "Dar Zeka"ların (Narrow AI) orkestrasyonu.

**Roller:**
*   **Mimar (Planner)**: Büyük hedefi küçük adımlara böler.
*   **Geliştirici (Executor)**: Adımları uygular.
*   **Denetçi (Critic)**: Sonucu doğrular.

### İletişim Protokolü
Ajanlar `JSON` tabanlı bir ortak dil kullanır.
`{ "source": "Mimar", "target": "Geliştirici", "task": "API endpoint yaz" }`

## 4. Hafıza (Memory)
Kısa süreli (RAM) ve uzun süreli (Vector DB) hafıza kullanımı.

*   **Short-term**: Konuşma geçmişi.
*   **Long-term**: Öğrenilen dersler (RAG yapısı ile).

---
*Bu vizyon, Meta Engineering projelerinde (AI Orchestrator) aktif olarak kullanılmaktadır.*
