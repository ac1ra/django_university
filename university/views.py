from django.shortcuts import render
from rest_framework.views import APIView

# Create your views here.
from django.http import HttpResponse
from rest_framework.viewsets import ModelViewSet

from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import University, UniversityCourse
from .serializers import UniversitySerializer, CourseSerializer, CourseStatsSerializer


class HealthCheckView(APIView):
    def get(self, request):
        data = {"healthy": True}
        return Response(data)


class UniversityViewSet(ModelViewSet):
    queryset = University.objects.all()
    serializer_class = UniversitySerializer
    http_method_names = ["get", "delete", "post", "patch"]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ["name", "courses__title"]
    ordering_fields = ["universities__duration_weeks"]
    filterset_fields = {
        "id": ["in"],
        "name": ["exact", "contains"],
    }

    @action(detail=True, methods=['get'], url_path="course-stats", url_name="course-statistic", serializer_class=CourseStatsSerializer)
    @action(detail=True, methods=['post'], url_path="course", url_name="course-university", serializer_class=CourseSerializer)
    def course_university(self, request, pk=None):
        course_serializer = self.get_serializer(data=request.data)
        course_serializer.is_valid(raise_exception=True)
        course_data = course_serializer.data
        university = self.get_object()
        UniversityCourse.objects.create(
            course_id=course_data["course"], university=university)
        univer_serializer = CourseSerializer(university)
        return Response(univer_serializer.data, status=201)
    # def course_university(self,request,pk=None):
    #     course_serializer = self.get_serializer(data=request.data)
    #     course_serializer.is_valid(raise_exception=True)
    #     course_data = course_serializer.data
    #     university = self.get_object()
    #     Course.objects.create(choice_id=course_data["title"], university=university)
    #     university_serializer = UniversitySerializer(university)
    #     return Response(university_serializer.data, status=201)
    # @action(detail=True,methods=['post'],url_path="stats",url_name="course-stats",serializer_class=CourseSerializer)


# def index(request):
#     return HttpResponse("Hello,world!")
