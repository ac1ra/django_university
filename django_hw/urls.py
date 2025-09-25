from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("university/", include("university.urls")),
    path('admin/', admin.site.urls),
]
