# Instagram Grup Paylaşımları

Instagram Direct Message gruplarından belirli tarih ve saatteki paylaşımları otomatik olarak çeken web uygulaması.

## 🚀 Özellikler

- **Dinamik Grup Listesi**: Instagram'dan otomatik grup yükleme
- **Tarih/Saat Filtreleme**: Belirli zaman aralığında paylaşım arama
- **Proxy Desteği**: HTTP/HTTPS/SOCKS5 proxy desteği
- **Bot Koruması**: Instagram'ın bot tespitini önleyen teknikler
- **Responsive Tasarım**: Mobil ve masaüstü uyumlu
- **Hamburger Menü**: Mobilde kompakt menü sistemi

## 🛠️ Teknolojiler

- **Backend**: Python Flask
- **Frontend**: HTML, CSS (Tailwind CSS), JavaScript
- **Proxy**: PySocks
- **Deployment**: Render.com, Gunicorn

## 📋 Gereksinimler

- Python 3.12+
- Instagram hesabı
- İnternet bağlantısı

## 🚀 Kurulum

### Yerel Kurulum

1. **Repository'yi klonlayın:**
```bash
git clone https://github.com/seghobs/isimal.git
cd isimal
```

2. **Virtual environment oluşturun:**
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

3. **Bağımlılıkları yükleyin:**
```bash
pip install -r requirements.txt
```

4. **Uygulamayı çalıştırın:**
```bash
python app.py
```

5. **Tarayıcıda açın:**
```
http://localhost:5000
```

### Render.com Deployment

1. **GitHub'a push edin:**
```bash
git add .
git commit -m "Initial commit"
git push origin main
```

2. **Render.com'da yeni servis oluşturun:**
   - GitHub repository'yi bağlayın
   - `render.yaml` otomatik konfigürasyon yapacak
   - Environment variables gerekirse ekleyin

## 🔧 Konfigürasyon

### Environment Variables

```bash
FLASK_DEBUG=false          # Production için false
FLASK_ENV=production       # Production environment
PORT=5000                  # Port (Render.com otomatik ayarlar)
```

### Proxy Ayarları

Uygulama içinden proxy ayarlayabilirsiniz:
- HTTP/HTTPS/SOCKS5 desteği
- Kullanıcı adı/şifre desteği
- Otomatik proxy rotasyonu

## 📱 Kullanım

1. **Giriş Yapın**: Instagram hesabınızla giriş yapın
2. **Grup Seçin**: DM kutusundaki gruplardan birini seçin
3. **Tarih/Saat Belirleyin**: Hangi zaman aralığında arama yapacağınızı belirleyin
4. **Başlatın**: Arama işlemini başlatın
5. **Sonuçları Görün**: Bulunan paylaşımları görüntüleyin

## 🚨 Güvenlik

- **Token Güvenliği**: Hassas bilgiler client'a gönderilmez
- **SSRF Koruması**: Resim proxy'de host kontrolü
- **Bot Tespiti**: Dinamik header'lar ve nav-chain
- **Rate Limiting**: Instagram API'ye nazik istekler

## 📁 Proje Yapısı

```
isimal/
├── app.py                 # Ana Flask uygulaması
├── requirements.txt       # Python bağımlılıkları
├── render.yaml           # Render.com konfigürasyonu
├── Procfile              # Alternative deployment
├── runtime.txt           # Python versiyonu
├── templates/
│   └── index.html        # Ana sayfa template'i
├── token.json            # Instagram token'ları (gitignore)
├── proxy.json            # Proxy ayarları (gitignore)
└── groups.json           # Grup listesi cache (gitignore)
```

## 🔄 Güncelleme

Grupları yenilemek için:
- "Grupları Yenile" butonuna tıklayın
- Instagram'dan yeni grup listesi çekilir
- Cache otomatik güncellenir

## 🐛 Sorun Giderme

### Yaygın Hatalar

1. **"Oturum bilgisi yok"**
   - Instagram'a giriş yapın
   - Token'ları yenileyin

2. **"Grup bulunamadı"**
   - Grupları yenileyin
   - Instagram hesabınızı kontrol edin

3. **"API isteği başarısız"**
   - Proxy ayarlarını kontrol edin
   - İnternet bağlantınızı kontrol edin

### Log Kontrolü

```bash
# Render.com logları
render logs --service ig-grup-paylasimlari

# Yerel loglar
python app.py 2>&1 | tee app.log
```

## 🤝 Katkıda Bulunma

1. Fork yapın
2. Feature branch oluşturun (`git checkout -b feature/amazing-feature`)
3. Commit yapın (`git commit -m 'Add amazing feature'`)
4. Push yapın (`git push origin feature/amazing-feature`)
5. Pull Request oluşturun

## 📄 Lisans

Bu proje MIT lisansı altında lisanslanmıştır.

## 📞 İletişim

- **GitHub**: [@seghobs](https://github.com/seghobs)
- **Repository**: [https://github.com/seghobs/isimal](https://github.com/seghobs/isimal)

## 🙏 Teşekkürler

- Instagram API topluluğu
- Flask framework
- Tailwind CSS
- Render.com hosting platformu

---

⭐ Bu projeyi beğendiyseniz yıldız vermeyi unutmayın!
