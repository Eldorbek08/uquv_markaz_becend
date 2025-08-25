from django.contrib.auth import get_user_model
from apps.courses.models import Course
from apps.rooms.models import Room
from apps.groups.models import Group
from django.utils.text import slugify

def run():
    User = get_user_model()
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser(username='admin', password='admin123', role='superadmin')
    # Courses
    for title in ["Python Basics","Math Skills"]:
        Course.objects.get_or_create(title=title, slug=slugify(title), defaults={"price_monthly": 300000, "duration_months": 3})
    # Rooms
    Room.objects.get_or_create(name="Room A", defaults={"capacity": 15})
    Room.objects.get_or_create(name="Room B", defaults={"capacity": 20})
    # Group
    teacher = User.objects.filter(role__in=['teacher','superadmin']).first()
    course = Course.objects.first()
    room = Room.objects.first()
    if teacher and course and room:
        Group.objects.get_or_create(name="G1", course=course, teacher=teacher, room=room)
    print("Seed completed")
