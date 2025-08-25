from rest_framework import serializers
from .models import Room, RoomBooking
from django.db.models import Q

class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = "__all__"

class RoomBookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomBooking
        fields = "__all__"

    def validate(self, data):
        room = data.get("room")
        date = data.get("date")
        start = data.get("start_time")
        end = data.get("end_time")
        qs = RoomBooking.objects.filter(room=room, date=date).exclude(
            id=self.instance.id if self.instance else None
        )
        overlap = qs.filter(
            Q(start_time__lt=end) & Q(end_time__gt=start)
        ).exists()
        if overlap:
            raise serializers.ValidationError("Xona bandligi to'qnashuvi (overlap) mavjud.")
        return data
