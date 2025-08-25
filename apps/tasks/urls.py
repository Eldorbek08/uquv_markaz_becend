from rest_framework.routers import DefaultRouter
from .views import StaffTaskViewSet, StudentAssignmentViewSet, AssignmentSubmissionViewSet

router = DefaultRouter()
router.register(r'staff', StaffTaskViewSet, basename='stafftask')
router.register(r'student', StudentAssignmentViewSet, basename='studentassignment')
router.register(r'submissions', AssignmentSubmissionViewSet, basename='assignmentsubmission')
urlpatterns = router.urls
