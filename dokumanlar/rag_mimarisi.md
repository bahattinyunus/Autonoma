# 🧠 RAG Sistemi Mimarisi (Retrieval Augmented Generation)

Bu doküman, bir Meta-Mühendislik projesinde "Kendi Dokümanlarınla Konuş" (Chat with PDF) sisteminin teknik mimarisini açıklar.

## Mimari Şema (Mermaid)

```mermaid
graph TD
    User[👷 Mühendis] --> |Soru Sorar| Frontend[💻 Web Arayüzü]
    Frontend --> |API İsteği| Backend[⚙️ Python/FastAPI Sunucu]
    
    subgraph "Bilgi İşleme (Ingestion)"
        PDF[📄 Teknik Şartnameler] --> Parser[📝 Text Splitter]
        Parser --> Chunks[🧩 Metin Parçaları]
        Chunks --> EmbedModel[🧠 Embedding Modeli (OpenAI/HuggingFace)]
        EmbedModel --> VectorDB[(🗄️ Vektör Veritabanı - Pinecone)]
    end

    subgraph "Sorgulama (Inference)"
        Backend --> |Soruyu Vektöre Çevir| EmbedModel
        EmbedModel --> |Benzerlik Araması| VectorDB
        VectorDB --> |Alakalı Dökümanları Getir| Backend
        Backend --> |Prompt + Dökümanlar| LLM[🤖 GPT-4 / Claude]
        LLM --> |Cevabı Üret| Backend
    end
    
    Backend --> |Teknik Cevap| Frontend
```

## Bileşenler

### 1. Vektör Veritabanı
Geleneksel veritabanları (SQL) kelime eşleşmesi yapar. Vektör veritabanları (Pinecone, ChromaDB) ise **anlam eşleşmesi** yapar.
*   *Örnek:* "Beton dayanımı zayıf" aramasını "C30 betonu mukavemet kaybı" ile eşleştirebilir.

### 2. Embedding Modeli
Metni sayılardan oluşan bir listeye (vektöre) çevirir. Bu sayede bilgisayar kelimelerin "anlamını" matematiksel uzaklık olarak hesaplar.

### 3. LLM (Orkestra Şefi)
Vektör veritabanından gelen ham bilgiyi alır, kullanıcının sorusuyla birleştirir ve akıcı, mantıklı bir cevap üretir.

## Meta-Mühendis için Önemi
Bu mimariyi kurmak, şirketin 50 yıllık teknik birikimini (PDF'ler, DWG notları), her an soru sorulabilen canlı bir asistana dönüştürür.
