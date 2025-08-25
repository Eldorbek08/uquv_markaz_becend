from rest_framework import viewsets, permissions
from .models import Exam, ExamResult
from .serializers import ExamSerializer, ExamResultSerializer

class ExamViewSet(viewsets.ModelViewSet):
    queryset = Exam.objects.select_related('group','created_by').all().order_by("-date")
    serializer_class = ExamSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ["group","type","date"]

class ExamResultViewSet(viewsets.ModelViewSet):
    queryset = ExamResult.objects.select_related('exam','student').all().order_by("-id")
    serializer_class = ExamResultSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ["exam","student","grade"]
