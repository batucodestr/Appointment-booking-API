from rest_framework.routers import DefaultRouter

from .views import BookingViewSet, ServiceViewSet

router = DefaultRouter()
router.register("services", ServiceViewSet)
router.register("bookings", BookingViewSet, basename="booking")

urlpatterns = router.urls