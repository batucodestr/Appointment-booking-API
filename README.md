## Languages

- 🇬🇧 English
- 🇹🇷 [Türkçe](README_tr.md)

# Appointment Booking API

A REST API for a salon or clinic, built with Django and Django REST Framework. Customers book services, and the API prevents double bookings.

## Features
- Services with a price and duration (owner manages, everyone can view)
- Customers book a service by choosing a start time; the end time is calculated automatically from the service duration
- **Double-booking prevention:** overlapping time slots are refused
- Bookings in the past are refused
- Cancelling a booking frees its time slot
- Customers see only their own bookings; the owner sees all
- Filter bookings by date: `?date=2026-11-10`
- Token authentication with two roles: owner (staff) and customer

## Tech
Python, Django, Django REST Framework, SQLite

## Run it locally
```bash
git clone https://github.com/sumi74/Appointment-booking-API.git
cd Appointment-booking-API
python -m venv venv
venv\Scripts\activate        # Mac/Linux: source venv/bin/activate
python -m pip install -r requirements.txt
copy config\.env.example config\.env   # Mac/Linux: cp config/.env.example config/.env  (then fill in SECRET_KEY)
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
# API docs (Swagger): http://127.0.0.1:8000/api/docs/
```

## Run the tests
```bash
python manage.py test
```

## Endpoints
| Method | Endpoint | Who | Purpose |
|---|---|---|---|
| POST | `/api/login/` | Anyone | Get an auth token |
| GET | `/api/services/` | Logged in | List services |
| POST/PUT/DELETE | `/api/services/` | Owner | Manage services |
| GET | `/api/bookings/` | Logged in | List your bookings (owner: all) |
| POST | `/api/bookings/` | Logged in | Create a booking |
| POST | `/api/bookings/{id}/cancel/` | Booking owner | Cancel a booking |

## Example: book a service
```json
POST /api/bookings/
{"service": 1, "start_time": "2026-11-10T10:00:00+03:00"}
```
The end time is calculated automatically. If the slot is taken, the API returns `400 This time slot is already booked.`