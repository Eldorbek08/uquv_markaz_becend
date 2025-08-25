from rest_framework import viewsets, permissions
from .models import Group, GroupStudent
from .serializers import GroupSerializer, GroupStudentSerializer

class GroupViewSet(viewsets.ModelViewSet):
    queryset = Group.objects.select_related('course','teacher','room').all().order_by("-id")
    serializer_class = GroupSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ["status", "course", "teacher"]
    search_fields = ["name"]

class GroupStudentViewSet(viewsets.ModelViewSet):
    queryset = GroupStudent.objects.select_related('group','student').all().order_by("-id")
    serializer_class = GroupStudentSerializer
    permission_classes = [permissions.IsAuthenticated]
    filterset_fields = ["group", "student", "is_active"]
