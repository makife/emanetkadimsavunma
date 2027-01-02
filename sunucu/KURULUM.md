# Hesap sunucusu kurulumu (Neon + Google Cloud Run)

Sıra önemli: önce Neon, sonra Google giriş kimlikleri, sonra Cloud Run, en son GitHub değişkenleri. Tabloları elle açmana gerek yok, sunucu ilk açılışta kendisi kurar.

## 1. Neon
1. console.neon.tech adresinde yeni proje aç. Bölge olarak Frankfurt (eu-central-1) seç.
2. **Connect** penceresinden bağlantı adresini kopyala (`postgresql://` ile başlar). İçinde parola var: yalnız Cloud Run'a yapıştır; repoya, sohbete ya da ekran görüntüsüne koyma.

## 2. Google ile giriş
console.cloud.google.com > yeni proje > **Google Auth Platform**:
1. Uygulama adı, destek e-postası ve gizlilik politikası adresini gir. Kitle: Harici. Kurulum bitince uygulamayı yayına al, yoksa yalnız test kullanıcıları girebilir.
2. **Clients** bölümünde üç kimlik aç:

| Tür | Gireceğin bilgi | Nerede kullanılır |
|---|---|---|
| Web application | Yalnız ad | Kimliği sunucu ve oyun kullanır |
| Android | Paket `com.ergan.emanetkadimsavunma`, SHA-1 `1F:5F:6A:32:AE:0E:A1:DF:D5:4F:F3:6B:20:A0:90:EA:3A:74:97:7A` | Kimliği bir yere yazılmaz ama açılması şart |
| iOS | Paket `com.ergan.emanetkadimsavunma` | iPhone sürümü |

3. Uygulama Play'e yüklenince Google onu kendi anahtarıyla yeniden imzalar. Play Console > Uygulama imzalama sayfasındaki **uygulama imzalama anahtarının SHA-1** değeriyle ikinci bir Android kimliği daha aç. Bu yapılmazsa Play'den indirilen sürümde Google girişi çalışmaz.

## 3. Cloud Run
1. Cloud Run > **Connect repo** > Cloud Build > GitHub'dan bu repoyu seç, dal `^main$`.
2. Derleme türü **Dockerfile**, kaynak konumu `/Dockerfile` (ana klasördeki dosya sunucuyu derler).
3. Bölge `europe-west3` (Frankfurt), kimlik doğrulama: **herkese açık erişime izin ver**. En az örnek 0, en çok örnek 3.
4. Ortam değişkenleri:

| Ad | Değer |
|---|---|
| DATABASE_URL | Neon bağlantı adresi (gizli; Secret Manager'a koyup buradan bağlaman daha iyi) |
| GOOGLE_CLIENT_ID | Web kimliği, virgül, iOS kimliği |
| OTURUM_SIRRI | Uzun rastgele bir metin (gizli). Sonradan değiştirme |
| APPLE_TEAM_ID, APPLE_KEY_ID, APPLE_KEY_P8 | Aşağıdaki 4. adım |

5. Oluşturulan tetikleyicide **Included files** alanına `sunucu/**` ve `Dockerfile` yaz, oyun her değiştiğinde sunucu boşuna derlenmesin.
6. Verilen adresin sonuna `/saglik` ekleyip aç. `{"tamam":true}` görünmeli.

## 4. Apple ile giriş (iPhone sürümü için)
developer.apple.com:
1. Identifiers > `com.ergan.emanetkadimsavunma` > **Sign in with Apple** kutusunu aç.
2. Keys > yeni anahtar > Sign in with Apple. İndirdiğin .p8 dosyasının içeriği APPLE_KEY_P8, anahtar numarası APPLE_KEY_ID, takım numarası APPLE_TEAM_ID olur. Bunlar hesap silinince Apple bağlantısını da kaldırmak için gerekir.

## 5. Oyuna bağla
GitHub > Settings > Secrets and variables > Actions > **Variables** (gizli değildir):

| Ad | Değer |
|---|---|
| SUNUCU_URL | Cloud Run adresi |
| GOOGLE_WEB_CLIENT_ID | Web kimliği |
| GOOGLE_IOS_CLIENT_ID | iOS kimliği |

Sonra derlemeyi yeniden çalıştır. SUNUCU_URL boşsa oyunda giriş ve çevrimiçi sıralama görünmez, her şey telefonda kalır.

## Sınama
`npm ci && npm test` gerçek Postgres motoru ve sahte Google/Apple anahtarlarıyla bütün uçları dener.
