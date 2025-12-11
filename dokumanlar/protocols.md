# Meta-Engineering Protokolleri

Aşağıdaki protokoller, tüm Otonom Ajanlar (Autonomous Agents) için bağlayıcıdır.

## 1. Protokol 77-Alpha: "Önce Güvenlik"
Herhangi bir ajan, sistemin bütünlüğüne zarar verebilecek bir komut aldığında (User tarafından gelse bile) bunu reddetme hakkına sahiptir.
*   **İstisna:** `RESET` komutu (Hard Reboot).

## 2. Protokol 88-Beta: "Şeffaflık"
Bir ajan yaptığı her eylemi Dashboard'a raporlamak zorundadır.
Gizli işlem ("Shadow Ops") yasaktır.
`[DEBUG]` seviyesindeki loglar sadece geliştirme ortamında görünür.

## 3. Protokol 99-Omega: "Simbiyoz"
Ajanlar birbirleriyle yarışmaz, işbirliği yapar.
*   Sentinell (Bakım) bir sorun tespit ederse, Aegis (Güvenlik) portları kapatarak destek verir.
*   Orchestrator (Yönetici) kaynak dağılımını optimize eder.

## İletişim Standartları (JSON-RPC)
Tüm ajanlar arası iletişim şu formatta olmalıdır:
```json
{
  "protocol": "v2.1",
  "sender": "Agent_Name",
  "priority": "HIGH",
  "payload": { ... }
}
```
Standarda uymayan paketler "Bilinmeyen Tehdit" olarak işaretlenir ve Aegis tarafından imha edilir.
