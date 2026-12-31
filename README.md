# Emanet: Kadim Savunma

<img src="mobil/magaza/play-ikon-512.png" width="160" alt="Emanet: Kadim Savunma ikonu">

Osmanlı mekânlarında geçen üç boyutlu aksiyon oyunu. Three.js (WebGL2) ile çalışır, modeller Blender'da üretilir, telefona Capacitor ile paketlenir.

| Klasör | İçerik |
|---|---|
| `index.html`, `src/` | Oyunun kendisi |
| `assets/` | Pişmiş mekân, karakter, silah, ses ve müzik dosyaları |
| `tools/` | Blender ve ses üretim betikleri, testler (yollar geliştirme ortamına göre sabit) |
| `mobil/` | App Store ve Google Play projesi |
| `android/` | Gradle gerektirmeyen küçük APK derleyicisi |

## Çalıştırma

    npm ci
    npx http-server .        # tarayıcıda

## Mağazalar

`main` dalına her push'ta GitHub Actions oyunu derler. Anahtarlar tanımlıysa Google Play iç test kanalına ve TestFlight'a gönderir. Kurulum: [mobil/KURULUM.md](mobil/KURULUM.md)

Sürüm adı `mobil/package.json` içindeki `version` alanından gelir. Derleme numarası her çalışmada kendiliğinden artar.

## Dış model

Nöbetçi yeniçeri: https://mint.gg/free-3d-models/ottoman-janissary-soldier (CC0 1.0)
