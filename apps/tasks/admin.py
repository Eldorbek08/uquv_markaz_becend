from django.contrib import admin
from .models import StaffTask, StudentAssignment, AssignmentSubmission
admin.site.register(StaffTask)
admin.site.register(StudentAssignment)
admin.site.register(AssignmentSubmission)
