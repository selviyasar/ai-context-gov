# Katkı rehberi

## Yeni kayıt eklemek

1. Bilginin başka bir kayıtta bulunmadığını `registry.yaml` üzerinden kontrol edin.
2. Doğru seviyeyi seçin: kurum, birim veya proje.
3. [`templates/context.md`](templates/context.md) dosyasını ilgili klasöre kopyalayıp doldurun. Dosya ve klasör adlarında küçük harf, rakam ve tire kullanın.
4. Kaydı `registry.yaml` dizinine ekleyin.
5. [README'deki](README.md#doğrulama) doğrulama komutunu çalıştırın.
6. Pull request açın.

## Kimlik ve yol

Kimlik, dosya yolundan türetilir:

| Dosya | Kimlik |
|---|---|
| `contexts/organization/ai-principles.md` | `organization/ai-principles` |
| `contexts/domains/finans/terimler.md` | `domains/finans/terimler` |

Yayınlanmış bir kimliği değiştirmeyin. Eski kaydı `deprecated` yapıp yerine geçeni `replaced_by` alanında gösterin.

## Mevcut kaydı değiştirmek

- `version` değerini [sürümleme kurallarına](GOVERNANCE.md#sürümleme) göre artırın.
- İçerik gözden geçirildiyse `last_reviewed` tarihini güncelleyin.

## İyi bir kayıt

- Tek konuyu anlatır.
- Kısa, açık ve doğrulanabilir cümleler kullanır.
- Üst seviyedeki kuralı tekrar etmez, `extends` ile ona bağlanır.
- Parola, anahtar, kişisel veri veya kurum içi bilgi içermez.
