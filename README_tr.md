## Diller

- 🇬🇧 [English](README.md)
- 🇹🇷 Türkçe


# Randevu Alma API'si

Django ve Django REST Framework kullanılarak geliştirilmiş, bir salon veya klinik için tasarlanmış bir REST API'sidir. Müşteriler hizmetler için randevu alabilir; API, çakışan randevuların oluşturulmasını engeller.

## Özellikler
- Fiyatı ve süresi belirlenmiş hizmetler (işletme sahibi tarafından yönetilir, herkes tarafından görüntülenebilir)
- Müşteriler bir başlangıç ​​saati seçerek randevu oluşturur; bitiş saati, hizmetin süresine göre otomatik olarak hesaplanır
- **Çakışma engelleme:** Zaman aralıkları çakışan randevu talepleri reddedilir
- Geçmiş tarihler için randevu oluşturulamaz
- Bir randevu iptal edildiğinde, ilgili zaman aralığı tekrar müsait hale gelir
- Müşteriler yalnızca kendi randevularını görebilir; işletme sahibi ise tüm randevuları görüntüleyebilir
- Tarihe göre randevu filtreleme: `?date=2026-11-10`
- İki farklı role (işletme sahibi/personel ve müşteri) sahip token tabanlı kimlik doğrulama sistemi

## Teknolojiler
Python, Django, Django REST Framework, SQLite

## Yerel ortamda çalıştırma
```bash
git clone https://github.com/sumi74/Appointment-booking-API.git
cd Appointment-booking-API
python -m venv venv
venv\Scripts\activate        # Mac/Linux: source venv/bin/activate
python -m pip install -r requirements.txt
copy config\.env.example config\.env   # Mac/Linux: cp config/.env.example config/.env  (ardından SECRET_KEY değerini doldurun)
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
# API dokümanı (Swagger): http://127.0.0.1:8000/api/docs/
```

## Testleri çalıştırma
```bash
python manage.py test
```

## Uç Noktalar (Endpoints)
| Metot | Uç Nokta | Kimler İçin | Amaç |
|---|---|---|---|
| POST | `/api/login/` | Herkes | Kimlik doğrulama token'ı alma |
| GET | `/api/services/` | Giriş yapmış kullanıcılar | Hizmetleri listeleme |
| POST/PUT/DELETE | `/api/services/` | İşletme sahibi | Hizmetleri yönetme |
| GET | `/api/bookings/` | Giriş yapmış kullanıcılar | Randevuları listeleme (işletme sahibi için tümü) |
| POST | `/api/bookings/` | Giriş yapmış kullanıcılar | Randevu oluşturma |
| POST | `/api/bookings/{id}/cancel/` | Randevu sahibi | Randevu iptal etme | ## Örnek: hizmet rezervasyonu yapma
```json
POST /api/bookings/
{"service": 1, "start_time": "2026-11-10T10:00:00+03:00"}
```
Bitiş zamanı otomatik olarak hesaplanır. Eğer ilgili zaman dilimi doluysa, API `400 This time slot is already booked.` (Bu zaman dilimi zaten rezerve edilmiş) yanıtını döndürür.