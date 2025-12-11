# Kestirimci Bakım (Predictive Maintenance) POC

Bu proje, dönen ekipmanlardan (motor, pompa vb.) alınan sensör verileriyle arıza tahmini yapma konseptini gösterir.

## Nasıl Çalışır?
1.  Kod, zamanla yıpranan bir makineyi simüle eder.
2.  Döngü sayısı arttıkça "titreşim" ve "sıcaklık" değerleri yükselir (Degradation Simulation).
3.  Model, bu verileri analiz ederek makinenin "Sağlık Skorunu" hesaplar.
4.  Sağlık skoru kritik seviyeye düştüğünde, makine bozulmadan **önce** bakım çağrısı yapar.

## Çalıştırma
```bash
python main.py
```
## Meta-Mühendislik Açısı
Klasik bakım "bozulunca tamir et" (Reactive) veya "her ay tamir et" (Preventive) mantığındadır. Meta-Mühendis ise veriye dayalı "gerektiğinde tamir et" (Predictive) sistemini kurar ve gereksiz bakım maliyetlerini sıfırlar.
