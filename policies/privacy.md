# Gizlilik politikası

## Gizlilik sınıfları

| Sınıf | Anlamı | Bu depoda |
|---|---|---|
| `public` | Herkesle paylaşılabilir | İzin verilir |
| `internal` | Yalnızca kurum içi | Yasak |
| `confidential` | Sınırlı kişilere açık | Yasak |

İzin verilen en yüksek sınıf `registry.yaml` içindeki `max_classification` alanındadır. Doğrulama betiği bu sınırı aşan kaydı reddeder. Depo herkese açık kaldığı sürece değer `public` kalmalıdır.

## Hiçbir sınıfta yer almaması gerekenler

- Parola, API anahtarı ve erişim belirteci
- Kimlik, sağlık ve finans bilgisi gibi kişisel veriler

Betik yalnızca beyan edilen sınıfı kontrol eder, metindeki gizli bilgiyi tanımaz. Bu kontrol gözden geçiren kişinin sorumluluğundadır.

## Yanlışlıkla paylaşım

Dosyayı silmek yetmez, bilgi git geçmişinde kalır. Açığa çıkan parola veya anahtarı hemen iptal edin ve merkezi yöneticiye haber verin.
