# ai-context-gov

Yapay zeka sistemlerine verilecek kurumsal bağlamın merkezi ve yönetilen kaynağı. İleride kurulacak MCP (Model Context Protocol) sunucusu, sunacağı bilgiyi bu depodan okuyacak.

> **Durum:** Kaynak yapı hazır, MCP sunucusu henüz yok. `contexts/` altındaki kayıtlar kurgusal örneklerdir ve taslak durumundadır.

> **Dikkat:** Bu depo herkese açıktır. Gerçek kurum bilgisi, kişisel veri veya parola eklemeyin.

## Temel ilkeler

1. **Tek kaynak:** Her bilgi tek bir kayıtta durur. Diğer kayıtlar onu kopyalamaz, ona başvurur.
2. **Belirli sorumluluk:** Her kaydın bir sahibi, sürümü ve durumu vardır.
3. **Önce onay:** MCP üzerinden yalnızca `approved` durumundaki kayıtlar sunulur.
4. **Merkezin önceliği:** Alt seviye ayrıntı ekler, üst seviyedeki kuralı geçersiz kılamaz.

## Bağlam seviyeleri

| Öncelik | Seviye | Klasör | İçerik |
|---|---|---|---|
| 1 | Kurum | `contexts/organization/` | Herkes için geçerli ilke ve kurallar |
| 2 | Birim | `contexts/domains/<birim>/` | Bir birime veya konuya özel bağlam |
| 3 | Proje | `contexts/projects/<proje>/` | Tek bir projeye özel bağlam |

## Depo yapısı

| Yol | Görevi |
|---|---|
| [`registry.yaml`](registry.yaml) | Tüm kayıtların merkezi dizini |
| [`GOVERNANCE.md`](GOVERNANCE.md) | Roller, onay akışı ve sürüm kuralları |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Kayıt ekleme ve değiştirme adımları |
| [`policies/`](policies/) | Erişim, gizlilik ve yaşam döngüsü politikaları |
| [`schemas/`](schemas/) | Kayıt ve dizin şemaları |
| [`templates/`](templates/) | Yeni kayıt şablonu |
| [`mcp/`](mcp/mapping.md) | Kayıtların MCP'ye nasıl eşleneceği |
| [`scripts/`](scripts/) | Doğrulama betiği ve testleri |
| [`presentation/`](presentation/index.html) | Projeyi anlatan HTML sunum; indirip tarayıcıda açın |

## Doğrulama

Python 3.9 veya üzeri gerekir.

```bash
python3 -m venv .venv
.venv/bin/pip install -r scripts/requirements.txt
.venv/bin/python scripts/validate.py
```

Aynı kontrol her push ve pull request'te GitHub Actions üzerinde çalışır.

## Yol haritası

- [x] Merkezi yapı, yönetişim kuralları ve otomatik doğrulama
- [ ] Gerçek birimlerin ve kayıt sahiplerinin belirlenmesi
- [ ] İlk kayıtların onaylanması
- [ ] Salt okunur MCP sunucusu
