from django.contrib import admin

# Register your models here.

from .models import Trainer, Course, Students

class TrainerAdmin(admin.ModelAdmin):
    list_display = ('Frist_name', 'Last_name', 'experience', 'email')

class CourseAdmin(admin.ModelAdmin):
    list_display = ('course_name', 'duration', 'trainer', 'image', 'description')
class StudentsAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'course')

admin.site.register(Trainer, TrainerAdmin)
admin.site.register(Course, CourseAdmin)
admin.site.register(Students, StudentsAdmin)
