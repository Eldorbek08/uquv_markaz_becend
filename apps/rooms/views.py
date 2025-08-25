from rest_framework import viewsets, permissions
from .models import Room, RoomBooking
from .serializers import RoomSerializer, RoomBookingSerializer

class RoomViewSet(viewsets.ModelViewSet):
    queryset = Room.objects.all().order_by("name")
    serializer_class = RoomSerializer
    permission_classes = [permissions.IsAuthenticated]

class RoomBookingViewSet(viewsets.ModelViewSet):
    queryset = RoomBooking.objects.select_related("room").all().order_by("-date", "-start_time")
    serializer_class = RoomBookingSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ["room", "date"]
