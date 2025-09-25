from django.contrib import admin
from . import models
# Register your models here.


@admin.register(models.University)
class UniversityAdmin(admin.ModelAdmin):
    list_display = ["name", "country"]


@admin.register(models.Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ["title","description"]

@admin.register(models.UniversityCourse)
class UniversityCourseAdmin(admin.ModelAdmin):
    list_display = ["course"]