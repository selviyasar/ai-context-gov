# Temel Yapay Zeka Sözlüğü Kılavuzu

Yapay zeka alanında sık karşılaşılan terimlerin kısa ve sade Türkçe açıklamaları. Teknik bilgi gerektirmez; konuya yeni başlayanlar için hazırlanmıştır.

## İçindekiler

- [Temel kavramlar](#temel-kavramlar)
- [Öğrenme yöntemleri](#öğrenme-yöntemleri)
- [Dil modelleri](#dil-modelleri)
- [Bağlam ve bilgi yönetimi](#bağlam-ve-bilgi-yönetimi)
- [Ajanlar ve araçlar](#ajanlar-ve-araçlar)
- [Güvenlik ve yönetişim](#güvenlik-ve-yönetişim)
- [Sık karıştırılan terimler](#sık-karıştırılan-terimler)

## Temel kavramlar

| Terim | İngilizcesi | Açıklama |
|---|---|---|
| Yapay zeka | Artificial intelligence (AI) | Dil anlama, görüntü tanıma, karar verme gibi genellikle insan zekası gerektiren işleri yapan sistemlerin genel adı. |
| Makine öğrenmesi | Machine learning (ML) | Kuralları tek tek yazmak yerine sistemin örnek verilerden örüntü öğrenmesi. |
| Derin öğrenme | Deep learning | Çok katmanlı sinir ağları kullanan makine öğrenmesi yöntemi. |
| Sinir ağı | Neural network | Birbirine bağlı basit hesaplama birimlerinden oluşan, beyinden esinlenmiş model yapısı. |
| Model | Model | Veriyle eğitilmiş, girdi alıp çıktı üreten sistem. |
| Parametre | Parameter | Modelin eğitim sırasında öğrendiği sayısal değerler. |
| Algoritma | Algorithm | Bir problemi çözmek için izlenen adımlar dizisi. |
| Veri kümesi | Dataset | Eğitim veya test için kullanılan düzenlenmiş veri topluluğu. |
| Üretken yapay zeka | Generative AI | Metin, görsel, ses veya kod gibi yeni içerik üreten yapay zeka. |

## Öğrenme yöntemleri

| Terim | İngilizcesi | Açıklama |
|---|---|---|
| Eğitim | Training | Modelin parametrelerinin veriye göre ayarlandığı süreç. |
| Çıkarım | Inference | Eğitilmiş modelin yeni bir girdi için sonuç üretmesi. |
| Denetimli öğrenme | Supervised learning | Doğru cevabı belli olan, etiketli verilerle öğrenme. |
| Denetimsiz öğrenme | Unsupervised learning | Etiketsiz verideki yapı ve grupları bulma. |
| Pekiştirmeli öğrenme | Reinforcement learning | Deneme yanılma ve ödül sinyaliyle öğrenme. |
| İnce ayar | Fine-tuning | Hazır bir modeli belirli bir iş için ek veriyle yeniden eğitme. |
| Aşırı öğrenme | Overfitting | Modelin eğitim verisini ezberleyip yeni veride başarısız olması. |

## Dil modelleri

| Terim | İngilizcesi | Açıklama |
|---|---|---|
| Büyük dil modeli | Large language model (LLM) | Çok büyük miktarda metinle eğitilmiş, dili işleyen ve üreten model. |
| Dönüştürücü | Transformer | Günümüzdeki dil modellerinin çoğunun temelindeki sinir ağı mimarisi. |
| Dikkat mekanizması | Attention | Modelin girdinin hangi bölümlerine ne kadar ağırlık vereceğini belirleyen yöntem. |
| Token | Token | Modelin metni işlerken kullandığı parça; bir kelime, kelime parçası veya işaret olabilir. |
| İstem | Prompt | Modele verilen soru, talimat veya girdi. |
| Sistem istemi | System prompt | Modelin genel davranışını ve sınırlarını belirleyen üst düzey talimat. |
| Sıcaklık | Temperature | Çıktının çeşitliliğini etkileyen ayar. Düşük değer daha tutarlı, yüksek değer daha çeşitli sonuç verir. |
| Halüsinasyon | Hallucination | Modelin yanlış veya uydurma bilgiyi doğruymuş gibi sunması. |
| Çok kipli model | Multimodal model | Metin, görsel ve ses gibi birden fazla veri türüyle çalışabilen model. |

## Bağlam ve bilgi yönetimi

| Terim | İngilizcesi | Açıklama |
|---|---|---|
| Bağlam | Context | Modelin yanıt verirken görebildiği bilgilerin tümü: talimatlar, konuşma geçmişi, belgeler. |
| Bağlam penceresi | Context window | Modelin tek seferde işleyebildiği en fazla token miktarı. |
| Bağlam mühendisliği | Context engineering | Modele doğru bilgiyi, doğru zamanda ve doğru miktarda sunma çalışması. |
| Bağlam yönetişimi | Context governance | Modele hangi bilginin, hangi kaynaktan, kimin yetkisiyle verileceğini kurallara bağlama. |
| Gömme | Embedding | Metin veya görselin anlamını temsil eden sayı dizisi. |
| Vektör veritabanı | Vector database | Gömmeleri saklayan ve anlamca benzer olanları bulan veritabanı. |
| Getirmeyle zenginleştirilmiş üretim | Retrieval-augmented generation (RAG) | Modelin yanıt vermeden önce ilgili belgeleri bulup bunlardan yararlanması. |

## Ajanlar ve araçlar

| Terim | İngilizcesi | Açıklama |
|---|---|---|
| Yapay zeka ajanı | AI agent | Bir hedefe ulaşmak için adımları planlayan ve araç kullanabilen sistem. |
| Araç kullanımı | Tool use | Modelin arama, hesaplama veya dosya işlemi gibi harici işlevleri çağırması. |
| Uygulama programlama arayüzü | API | Yazılımların birbiriyle konuşmasını sağlayan arayüz. |
| Model Bağlam Protokolü | Model Context Protocol (MCP) | Yapay zeka uygulamalarını veri kaynaklarına ve araçlara bağlamak için kullanılan açık standart. |

## Güvenlik ve yönetişim

| Terim | İngilizcesi | Açıklama |
|---|---|---|
| Yapay zeka yönetişimi | AI governance | Yapay zekanın sorumlu kullanımı için konulan kural, rol ve denetim süreçleri. |
| Önyargı | Bias | Veriden veya tasarımdan kaynaklanan sistematik ve adil olmayan sonuçlar. |
| Açıklanabilirlik | Explainability | Bir modelin neden belirli bir sonuca vardığının anlaşılabilmesi. |
| Hizalama | Alignment | Sistemin insan niyeti ve değerleriyle uyumlu davranmasını sağlama çalışması. |
| Koruma önlemleri | Guardrails | Zararlı veya istenmeyen çıktı ve eylemleri sınırlayan kontroller. |
| İstem enjeksiyonu | Prompt injection | Girdiye veya belgelere gizlenen talimatlarla modeli yanlış yönlendirme saldırısı. |
| Döngüde insan | Human in the loop | Önemli kararlarda insan onayı veya denetimi bulundurma. |

## Sık karıştırılan terimler

- **Yapay zeka, makine öğrenmesi, derin öğrenme:** İç içe geçen kavramlardır. Derin öğrenme makine öğrenmesinin, makine öğrenmesi de yapay zekanın bir alt alanıdır.
- **Eğitim ve çıkarım:** Eğitim modelin öğrendiği aşama, çıkarım ise öğrendiğini kullandığı aşamadır.
- **İnce ayar ve RAG:** İnce ayar modelin parametrelerini değiştirir. RAG modeli değiştirmez, yanıt anında ona ek bilgi verir.
- **Bağlam ve eğitim verisi:** Eğitim verisi modele önceden öğretilmiştir. Bağlam ise o anki konuşmada modele sunulan bilgidir.

## Güvenli kullanım için kısa öneriler

1. Önemli bilgileri güvenilir bir kaynaktan doğrula.
2. Parola, kimlik numarası gibi gizli bilgileri paylaşma.
3. İstemde amacı, bağlamı ve beklediğin biçimi açıkça belirt.
4. Sağlık, hukuk ve finans gibi konularda son kararı uzmana danışarak ver.
