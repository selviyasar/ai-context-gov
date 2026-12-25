# Yönetişim

## Roller

| Rol | Sorumluluk | Şu anki kişi |
|---|---|---|
| Merkezi yönetici | Yapıyı, politikaları ve kurum seviyesini yönetir; son onayı verir | `selviyasar` |
| Bağlam sahibi | Kaydın doğruluğundan ve düzenli gözden geçirilmesinden sorumludur | Kaydın `owner` alanı |
| Katkı sağlayan | Yeni kayıt veya değişiklik önerir | Herkes |

## Karar yetkisi

| Değişiklik | Onaylayan |
|---|---|
| Kurum seviyesi, politikalar, şemalar, dizin yapısı | Merkezi yönetici |
| Birim ve proje kayıtları | Bağlam sahibi ve merkezi yönetici |

Dosya sorumlulukları [`.github/CODEOWNERS`](.github/CODEOWNERS) içinde tutulur. Ekip büyüdüğünde GitHub'da `main` için dal koruması açılarak onay zorunlu hale getirilmelidir. Bu ayar şu an açık değildir.

## Onay akışı

`draft` → `in_review` → `approved` → `deprecated`

Durumların anlamı ve geçiş koşulları [yaşam döngüsü politikasındadır](policies/lifecycle.md).

## Öncelik ve çelişki

1. Sıra: kurum > birim > proje.
2. Alt kayıt, dayandığı üst kayıtları `extends` alanında belirtir.
3. Çelişki bulunursa üst kayıt geçerlidir ve alt kayıt düzeltilir.
4. Üst kural hatalıysa istisna yazılmaz, üst kaydın kendisi değiştirilir.

Doğrulama betiği `extends` bağlantılarını denetler. İki metnin anlamca çelişip çelişmediğini ise onaylayan kişi kontrol eder.

## Sürümleme

Her kayıt ayrı ayrı `ANA.ALT.YAMA` biçiminde sürümlenir.

| Artış | Ne zaman |
|---|---|
| Ana | Kural değişir veya kaldırılırsa |
| Alt | Yeni bilgi eklenirse |
| Yama | Anlamı değiştirmeyen düzeltmelerde |
