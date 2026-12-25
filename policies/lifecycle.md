# Yaşam döngüsü politikası

| Durum | Anlamı | MCP'de sunulur mu |
|---|---|---|
| `draft` | Hazırlanıyor | Hayır |
| `in_review` | Onay bekliyor | Hayır |
| `approved` | Geçerli ve resmi | Evet |
| `deprecated` | Kullanımdan kalktı | Hayır |

## Geçiş koşulları

- **`approved`:** `last_reviewed` dolu olmalı ve `extends` ile bağlanılan tüm kayıtlar da onaylı olmalıdır.
- **`deprecated`:** Yerine geçen kayıt varsa `replaced_by` ile gösterilir. Dosya silinmez.

## Düzenli gözden geçirme

Onaylı kayıtlar en geç `registry.yaml` içindeki `review_interval_days` süresinde bir gözden geçirilir. Süresi geçen kayıt için doğrulama betiği uyarı verir ama kontrolü başarısız saymaz.
