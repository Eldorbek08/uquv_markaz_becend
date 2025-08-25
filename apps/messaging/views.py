from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import SmsTemplate, SmsLog, Broadcast
from .serializers import SmsTemplateSerializer, SmsLogSerializer, BroadcastSerializer
from django.utils import timezone

class SmsTemplateViewSet(viewsets.ModelViewSet):
    queryset = SmsTemplate.objects.all().order_by("code")
    serializer_class = SmsTemplateSerializer
    permission_classes = [permissions.IsAuthenticated]

class SmsLogViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SmsLog.objects.all().order_by("-created_at")
    serializer_class = SmsLogSerializer
    permission_classes = [permissions.IsAuthenticated]

class BroadcastViewSet(viewsets.ModelViewSet):
    queryset = Broadcast.objects.all().order_by("-created_at")
    serializer_class = BroadcastSerializer
    permission_classes = [permissions.IsAuthenticated]

    @action(detail=True, methods=['post'])
    def send_now(self, request, pk=None):
        broadcast = self.get_object()
        broadcast.status = "sent"
        broadcast.save(update_fields=["status"])
        SmsLog.objects.create(recipient_phone="+998000000000", message=broadcast.content, status="sent", sent_at=timezone.now())
        return Response({"status":"queued"})
