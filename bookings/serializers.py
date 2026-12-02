from datetime import timedelta

from django.utils import timezone
from rest_framework import serializers

from .models import Booking, Service


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = ["id", "name", "price", "duration_minutes"]


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ["id", "customer", "service", "start_time", "end_time", "status", "created_at"]
        read_only_fields = ["customer", "end_time", "status", "created_at"]

    def validate_start_time(self, value):
        if value < timezone.now():
            raise serializers.ValidationError("Start time must be in the future or present.")
        return value


    def validate(self, data):
        start = data["start_time"]
        end = start + timedelta(minutes=data["service"].duration_minutes)

        if end < start:
            raise serializers.ValidationError("End time must be after start time.")

        clash = Booking.objects.filter(
            status="booked", start_time__lt=end, end_time__gt=start
        ).exists()

        if clash:
            raise serializers.ValidationError("This time slot is already booked.")
        data["end_time"] = end

        return data