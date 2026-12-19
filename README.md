# ZETA · Türkçe kişisel asistan

ZETA, günlük görevleri ve staj başvurularını tek ekranda takip etmek için geliştirilmiş bir kişisel asistan. Türkçe sohbet ve görev planlama için bilgisayarda çalışan bir dil modelini kullanıyor. Ajanda, başvuru takibi ve takvim aktarımı model kapalıyken de çalışıyor.

**Python 3.10+** · **Ollama** · **Qwen3 4B Instruct** · **HTML / CSS / JavaScript**

## Bir başvuruyu takip etme

1. **Profil ve AI** bölümüne adını ve başvuru metnini yazıp kaydet.
2. **Başvurular** sekmesinde bir şirket ekle. Başvurduğunda durumu *Başvuruldu* olarak değiştir ve takip tarihi seç.
3. Takip günü sohbete **Takipleri hazırla** yaz. ZETA zamanı gelen kayıtları bulur ve onayınla taslakları hazırlar. Önceki taslaklar korunur.
4. Metni kontrol edip Gmail’de aç. Gönderim ve dosya ekleme kullanıcıya aittir.

## Kurulum

[Python](https://www.python.org/downloads/) ve [Ollama](https://ollama.com/download) kuruluysa depo klasöründe şu komutları çalıştır.

```bash
ollama pull qwen3:4b-instruct
python zeta.py
```

Modeli yalnızca ilk kullanımda indirmen gerekir. Ollama açıkken tarayıcıda [ZETA](http://127.0.0.1:18746/) açılır. Sunucuyu durdurmak için terminalde Ctrl+C kullan.

Windows’ta ayrı pencere için ikinci komut yerine `python pencere.py` çalıştır. Bu seçenek Chrome veya Edge altyapısını kullanır. İki başlatıcıyı aynı anda çalıştırma.

- Metin tabanlı PDF desteği için isteğe bağlı olarak `python -m pip install pypdf` çalıştır. DOCX ve TXT için ek paket gerekmez.
- Yalnızca ajandayı ve başvuru ekranlarını denemek için `index.html` dosyasını açabilirsin. Dosya modu ve sunucu modu farklı kayıt alanları kullanır.

## Örnekler

| Mod | Örnek | Sonuç |
| --- | --- | --- |
| Sohbet | Yarın: CV’yi güncelle | Tarihli görev ekler. |
| Sohbet | Günümü planla | Tarihi gelen işleri ve tarihsiz görevleri sıralar. |
| Görev planla | Yarın CV hazırla, ertesi gün mülakat çalış | Modelin önerdiği adımları onaydan sonra ajandaya ekler. |
| Araştır | Yenilenebilir enerji | Türkçe Vikipedi girişlerini ve Google Haberler başlıklarını kaynak bağlantılarıyla gösterir. |
| Sohbet | Not defteri aç | Windows’ta onay aldıktan sonra uygulamayı açar. |

Şirket listeleri CSV ile içe ve dışa aktarılabilir. Açık görevler ve takip tarihleri ICS takvim dosyasına kaydedilebilir. Sesli giriş ve seslendirme desteği kullanılan tarayıcıya bağlıdır.

## Nasıl çalışıyor?

- **index.html** sohbeti, görevleri ve başvuruları yönetir. Bazı komutlar doğrudan arayüzde işlenir.
- **zeta.py** yerel HTTP sunucusunu çalıştırır, Ollama ile iletişim kurar ve araştırma kaynaklarını sorgular. Modelin serbest sistem komutu çalıştırma yetkisi yoktur.
- **pencere.py** Windows için isteğe bağlı pencere başlatıcısıdır.

## Veriler ve sınırlar

Sohbetler, profil ve başvurular tarayıcının yerel depolama alanında şifrelenmeden tutulur. **Veriler** bölümünden JSON yedeği alabilirsin. Kişisel yedeklerini veya CV’ni depoya ekleme. Bu dağıtım ayrı bir kayıt alanıyla başlar.

Sohbet için son sekiz mesajın her birinden en fazla 800 karakter ve seçilen profil veya ajanda bilgileri yerel modele iletilir. Araştırmada onaylanan sorgu dış hizmetlere gider. Ses tanıma tarayıcının çevrim içi hizmetini kullanabilir. Gmail bağlantıları açıldığında ilgili içerik Google’a aktarılır.

Araştırma tam metin haber taraması yapmaz. Modelin özetlerini ve önerdiği tarihleri kontrol et. Uygulama kapalıyken arka planda takip veya bildirim çalışmaz.

## Testler

```bash
python -m unittest -v
```

Testler yerel model seçimini, sohbet geçmişini, erişilemeyen kaynakları ve DOCX okumayı örnek verilerle denetler. İnternet veya kurulu bir model gerektirmez.
