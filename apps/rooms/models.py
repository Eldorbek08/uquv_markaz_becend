from django.db import models
from apps.core.models import TimeStampedModel

class Room(TimeStampedModel):
    name = models.CharField(max_length=120, unique=True)
    capacity = models.PositiveIntegerField(default=1)
    location = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class RoomBooking(TimeStampedModel):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='bookings')
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    group = models.ForeignKey('groups.Group', on_delete=models.SET_NULL, null=True, blank=True, related_name='room_bookings')
    status = models.CharField(max_length=20, default='booked')

    class Meta:
        unique_together = ("room", "date", "start_time", "end_time")
