from rest_framework import viewsets, permissions
from .models import StaffTask, StudentAssignment, AssignmentSubmission
from .serializers import StaffTaskSerializer, StudentAssignmentSerializer, AssignmentSubmissionSerializer

class StaffTaskViewSet(viewsets.ModelViewSet):
    queryset = StaffTask.objects.select_related('assigned_by','assigned_to').all().order_by("-id")
    serializer_class = StaffTaskSerializer
    permission_classes = [permissions.IsAuthenticated]

class StudentAssignmentViewSet(viewsets.ModelViewSet):
    queryset = StudentAssignment.objects.select_related('group','created_by').all().order_by("-id")
    serializer_class = StudentAssignmentSerializer
    permission_classes = [permissions.IsAuthenticated]

class AssignmentSubmissionViewSet(viewsets.ModelViewSet):
    queryset = AssignmentSubmission.objects.select_related('assignment','student','reviewed_by').all().order_by("-id")
    serializer_class = AssignmentSubmissionSerializer
    permission_classes = [permissions.IsAuthenticated]
