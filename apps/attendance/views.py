from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import AttendanceSession, AttendanceRecord
from .serializers import AttendanceSessionSerializer, AttendanceRecordSerializer
from django.db import transaction

class AttendanceSessionViewSet(viewsets.ModelViewSet):
    queryset = AttendanceSession.objects.select_related('group','taken_by').all().order_by("-date")
    serializer_class = AttendanceSessionSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ["group","date"]

    @action(detail=True, methods=["post"])
    def mark(self, request, pk=None):
        session = self.get_object()
        payload = request.data if isinstance(request.data, list) else request.data.get("records", [])
        if not isinstance(payload, list):
            return Response({"detail":"records must be a list"}, status=400)
        with transaction.atomic():
            items = []
            for row in payload:
                rec, _ = AttendanceRecord.objects.update_or_create(
                    session=session,
                    student_id=row.get("student"),
                    defaults={"status": row.get("status","present"), "comment": row.get("comment","")},
                )
                items.append(rec)
        return Response(AttendanceRecordSerializer(items, many=True).data)
