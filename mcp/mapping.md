# MCP eşleme tasarımı

Bu belge, kayıtların ileride kurulacak MCP sunucusunda nasıl sunulacağını tanımlar. Sunucu henüz yazılmamıştır.

**Temel alınan belirtim:** [MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). Geliştirmeye başlarken daha yeni bir sürüm olup olmadığı kontrol edilmelidir.

## Yaklaşım

Her onaylı kayıt, MCP'de bir **resource** olarak sunulur. Resource'lar modele bağlam sağlamak için tasarlanmıştır ve bu deponun amacına doğrudan karşılık gelir.

```text
registry.yaml → kayıtları oku → doğrula → yalnızca approved → MCP resources
```

## Alan eşlemesi

| MCP alanı | Kaynağı |
|---|---|
| `uri` | `context://ai-context-gov/` + `id` |
| `name` | `id` |
| `title` | `title` |
| `description` | `description` |
| `mimeType` | `text/markdown` |
| `annotations.audience` | `audience` |
| `annotations.priority` | Seviyeye göre: kurum `1.0`, birim `0.8`, proje `0.6` |
| `annotations.lastModified` | Dosyanın son git commit zamanı (ISO 8601) |

`priority` istemci için yalnızca bir ipucudur, kurum kuralının önceliğini garanti etmez. Bu nedenle sunucu, bir kaydın `extends` zincirini de istemciye görünür kılmalıdır. Kayıt metni üst bilgisiyle birlikte döndürülürse sahip, sürüm ve `extends` bilgisi korunur.

Örnek (kayıt onaylandıktan sonra):

```json
{
  "uri": "context://ai-context-gov/organization/ai-principles",
  "name": "organization/ai-principles",
  "title": "Kurumsal yapay zeka ilkeleri",
  "mimeType": "text/markdown",
  "annotations": {
    "audience": ["user", "assistant"],
    "priority": 1.0
  }
}
```

## Sunucu davranışı

| Konu | Kural |
|---|---|
| Listeleme | `resources/list` yalnızca `approved` kayıtları döndürür |
| Okuma | `resources/read` yalnızca dizindeki kimlikleri kabul eder; istekten dosya yolu üretmez |
| Bulunamayan kayıt | `-32602` hatası. Onaysız kayıt için de aynı yanıt verilir |
| Önbellek | Liste ve okuma yanıtlarında `ttlMs` ve `cacheScope` zorunludur. Bu depodaki kayıtlar için `cacheScope: "public"` kullanılabilir |
| Değişiklik bildirimi | İsteğe bağlı; `subscriptions/listen` üzerinden. İlk sürümde `ttlMs` yeterlidir |
| Yazma | Yok. Değişiklikler depo üzerinden yapılır |

## Sunucu aşamasında verilecek kararlar

- Çalışma biçimi: yerel (stdio) veya uzak (Streamable HTTP)
- `ttlMs` süresi
- Gizli kayıtlar gerekirse kimlik doğrulama ve ayrı kaynak
- Resource desteği olmayan istemciler için salt okunur bir arama aracı (tool)
