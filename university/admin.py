from django.contrib import admin
from . import models
# Register your models here.


@admin.register(models.University)
class UniversityAdmin(admin.ModelAdmin):
    list_display = ["name"]


@admin.register(models.Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ["title"]
