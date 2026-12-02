from django.utils.dateparse import parse_date
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Booking, Service
from core.permissions import IsOwnerOrReadOnly
from .serializers import BookingSerializer, ServiceSerializer


class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
    permission_classes = [IsOwnerOrReadOnly]


class BookingViewSet(viewsets.ModelViewSet):
    serializer_class = BookingSerializer
    http_method_names = ["get", "post", "head", "options"]

    def get_queryset(self):
        user = self.request.user
        qs = Booking.objects.all() if user.is_staff else Booking.objects.filter(customer=user)
        try:
            date = parse_date(self.request.query_params.get("date", ""))
        except ValueError:
            date = None
        if date:
            qs = qs.filter(start_time__date=date)
        return qs.order_by("start_time")

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)

    @action(detail=True, methods=["post"])
    def cancel(self, request, pk=None):
        booking = self.get_object()
        if booking.status == "cancelled":
            return Response({"detail": "Booking is already cancelled."}, status=400)
        booking.status = "cancelled"
        booking.save()
        return Response(self.get_serializer(booking).data)