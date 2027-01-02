# Emanet: Kadim Savunma mağaza sürümü (iOS ve Android)

Gerekenler: Node 24, Android için Android Studio, iOS için Mac ve Xcode, RevenueCat hesabı.

## 1. Ürünleri aç
App Store Connect ve Google Play Console'da aynı kimliklerle "tüketilebilir" ürün aç. Fiyatı sen belirlersin, oyun mağazadaki fiyatı gösterir.

| Kimlik | Verdiği |
|---|---|
| akce_avuc | 1.500 akçe |
| akce_kese | 5.000 akçe |
| akce_torba | 12.000 akçe |
| akce_sandik | 28.000 akçe |
| akce_hazine | 75.000 akçe |
| akce_saray | 180.000 akçe |
| baslangic_paketi | 5.000 akçe, Yeniçeri, her azıktan 2 |
| reklamsiz | Reklamları kalıcı kaldırır |

`reklamsiz` farklıdır: App Store Connect'te **Non-Consumable** (tüketilmeyen) aç, RevenueCat'te Google ürününü **consumable işaretleme**. Yoksa telefon değişince geri yüklenemez.

## 2. RevenueCat
1. Yeni proje aç, App Store ve Play Store uygulamalarını ekle (paket adı: `com.ergan.emanetkadimsavunma`).
2. Ürünleri içeri al. `reklamsiz` dışındaki Google ürünlerini "consumable" işaretle. Bu işaret olmazsa aynı paket ikinci kez alınamaz.
3. İki genel SDK anahtarını `REVENUECAT_IOS` ve `REVENUECAT_ANDROID` değişkenlerine (bilgisayarda derliyorsan `ayar.json` içine) yaz (`appl_` ve `goog_` ile başlar).

## 3. Otomatik gönderim (GitHub Actions)
`main` dalına her push'ta `.github/workflows/magaza.yml` çalışır: Android'de imzalı AAB ve APK, iOS'ta arşiv üretir, sonra test kanallarına yükler. Eksik anahtar varsa o gönderim atlanır, derleme yine yapılır. Herkese açık yayına geçişi mağaza panelinden sen onaylarsın.

Repo > Settings > Secrets and variables > Actions > **Secrets**:

| Ad | Nereden |
|---|---|
| ANDROID_KEYSTORE_BASE64 | İmza anahtarının base64 hali (`base64 -w0 usturlap.keystore`) |
| ANDROID_KEYSTORE_PAROLA | Anahtarın parolası |
| PLAY_SERVICE_ACCOUNT_JSON | Google Cloud'da hizmet hesabı aç, Google Play Android Developer API'yi etkinleştir, JSON anahtar indir. Hesabın e-postasını Play Console > Kullanıcılar ve izinler'e ekle, test kanallarına yayınlama izni ver |
| APPSTORE_API_KEY_P8 | App Store Connect > Users and Access > Integrations > App Store Connect API. **Admin** yetkili anahtar aç, .p8 dosyasının tüm içeriğini yapıştır |
| APPSTORE_API_KEY_ID | Aynı sayfadaki Key ID |
| APPSTORE_API_ISSUER_ID | Aynı sayfadaki Issuer ID |
| APPLE_TEAM_ID | developer.apple.com > Membership, 10 karakterli Team ID |

Aynı sayfada **Variables** (gizli değil, isteğe bağlı): `REVENUECAT_IOS`, `REVENUECAT_ANDROID`, `SUNUCU_URL`, `GOOGLE_WEB_CLIENT_ID`, `GOOGLE_IOS_CLIENT_ID`, `PLAY_KANAL` (boşsa `alpha`: kapalı test; virgülle birden çok kanal yazılabilir).

İlk seferde elle yapılacaklar:
1. Play Console'da uygulamayı aç ve ilk AAB'yi elle yükle. Dosya, Actions çalışmasının altındaki `emanet-android-…` paketinde.
2. developer.apple.com'da `com.ergan.emanetkadimsavunma` kimliğini In-App Purchase açık olarak kaydet, App Store Connect'te uygulamayı aç.

## Bilgisayarda derleme

    npm ci
    cd mobil
    npm ci
    npm run android
    npm run ios

## 4. Dene
Android: Play Console'da iç test kanalına yükle, hesabını lisanslı test kullanıcısı yap. iOS: TestFlight veya Sandbox hesabı.

## 5. Hesap, bulut kaydı ve çevrimiçi sıralama
Sunucu `sunucu/` klasöründe, kurulumu `sunucu/KURULUM.md` dosyasında. `SUNUCU_URL` boş kalırsa oyunda giriş ve herkese açık sıralama görünmez.

## 6. Reklamlar (Google AdMob)
Kurgu: dev yenilip mekân bitince sonuç ekranından önce geçiş reklamı (ilk iki zaferde ve son reklamdan sonraki 2,5 dakikada çıkmaz). Oyuncu isterse ödüllü reklam: markette günde 5 kez 100 akçe, sonuç ekranında akçeyi katlama (en çok 1.500), yenilince oyunda bir kez devam.

1. admob.google.com'da hesap aç, Android ve iOS uygulamasını ekle. Her birinde bir **Geçiş (Interstitial)** ve bir **Ödüllü (Rewarded)** reklam birimi aç.
2. **Gizlilik ve mesajlaşma** bölümünde Avrupa izin mesajını oluşturup yayınla. Yayınlanmazsa Avrupa'da izin sorulamaz.
3. Engelleme denetimlerinden kumar, alkol gibi istemediğin kategorileri kapat.
4. GitHub > Settings > Secrets and variables > Actions > **Variables**:

| Ad | Değer |
|---|---|
| ADMOB_ANDROID_APP, ADMOB_IOS_APP | Uygulama kimliği (içinde `~` var) |
| ADMOB_ANDROID_GECIS, ADMOB_IOS_GECIS | Geçiş birimi (içinde `/` var) |
| ADMOB_ANDROID_ODUL, ADMOB_IOS_ODUL | Ödüllü birim (içinde `/` var) |
| REKLAM_DENEME | Yayına çıkana kadar `1`. Google'ın deneme reklamları görünür. Herkese açık yayından önce sil |

**Kendi gerçek reklamını izleyip tıklama, AdMob hesabı kapatılır.** Denemeleri `REKLAM_DENEME=1` ile yap.

5. `app-ads.txt`: AdMob'un verdiği satırı bu adla Netlify sitesinin en üst klasörüne koy, mağaza kaydındaki web sitesi alanına Netlify adresini yaz.

Mağaza beyanları: Play Console > Uygulama içeriği'nde "Reklam içeriyor: Evet", reklam kimliği kullanımı "Evet, reklamcılık". Veri güvenliği formunda yaklaşık konum, cihaz kimlikleri, uygulama etkileşimleri ve tanılama verilerini reklam amacıyla toplanıyor ve paylaşılıyor diye işaretle. App Store gizlilik bölümünde aynı verileri "Third-Party Advertising" altında gir, izleme için "hayır" de (izleme izni istenmiyor, kişiselleştirilmemiş reklam gösteriliyor).
