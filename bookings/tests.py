from datetime import timedelta

from django.contrib.auth.models import User
from django.utils import timezone
from rest_framework.test import APITestCase

from .models import Service


class BookingAPITests(APITestCase):
    def setUp(self):
        self.owner = User.objects.create_user("owner", password="pass12345", is_staff=True)
        self.customer = User.objects.create_user("customer1", password="pass12345")
        self.other = User.objects.create_user("customer2", password="pass12345")
        self.service = Service.objects.create(
            name="Haircut", price=20000, duration_minutes=30
        )
        self.start = (timezone.now() + timedelta(days=7)).replace(
            hour=10, minute=0, second=0, microsecond=0
        )

    def book(self, start):
        return self.client.post(
            "/api/bookings/",
            {"service": self.service.id, "start_time": start.isoformat()},
            format="json",
        )

    def test_end_time_is_calculated(self):
        self.client.force_authenticate(self.customer)
        response = self.book(self.start)
        self.assertEqual(response.status_code, 201)
        self.assertEqual(response.data["status"], "booked")

    def test_cannot_double_book(self):
        self.client.force_authenticate(self.customer)
        self.book(self.start)
        self.client.force_authenticate(self.other)
        self.assertEqual(self.book(self.start).status_code, 400)
        self.assertEqual(self.book(self.start + timedelta(minutes=15)).status_code, 400)

    def test_back_to_back_is_allowed(self):
        self.client.force_authenticate(self.customer)
        self.book(self.start)
        response = self.book(self.start + timedelta(minutes=30))
        self.assertEqual(response.status_code, 201)

    def test_cancelled_slot_can_be_rebooked(self):
        self.client.force_authenticate(self.customer)
        booking_id = self.book(self.start).data["id"]
        cancel = self.client.post(f"/api/bookings/{booking_id}/cancel/")
        self.assertEqual(cancel.status_code, 200)
        self.assertEqual(self.book(self.start).status_code, 201)

    def test_cannot_book_in_the_past(self):
        self.client.force_authenticate(self.customer)
        response = self.book(timezone.now() - timedelta(days=1))
        self.assertEqual(response.status_code, 400)

    def test_customers_see_only_their_own_bookings(self):
        self.client.force_authenticate(self.customer)
        self.book(self.start)
        self.client.force_authenticate(self.other)
        self.assertEqual(len(self.client.get("/api/bookings/").data), 0)
        self.client.force_authenticate(self.owner)
        self.assertEqual(len(self.client.get("/api/bookings/").data), 1)

    def test_customer_cannot_add_service(self):
        self.client.force_authenticate(self.customer)
        response = self.client.post(
            "/api/services/",
            {"name": "Massage", "price": "30000", "duration_minutes": 60},
            format="json",
        )
        self.assertEqual(response.status_code, 403)