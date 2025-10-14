from django.shortcuts import render
from rest_framework.views import APIView
from django.core.exceptions import ObjectDoesNotExist
# Create your views here.
from rest_framework.viewsets import ModelViewSet

from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .models import University, UniversityCourse
from .serializers import UniversitySerializer, CourseSerializer
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAuthenticated

class HealthCheckView(APIView):
    def get(self, request):
        data = {"healthy": True}
        return Response(data)


class UniversityViewSet(ModelViewSet):

    authentication_classes = [TokenAuthentication]
    permission_classes = [IsAuthenticated]
    
    queryset = University.objects.all()
    serializer_class = UniversitySerializer
    http_method_names = ["get", "delete", "post", "patch"]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    search_fields = ["name, courses__title"]
    ordering_fields = ["universities__duration_weeks"]
    filterset_fields = {
        "id": ["in"],
        "name": ["exact"]
    }

    @action(detail=True,methods=['get'],url_path="course",url_name="course-university",serializer_class=CourseSerializer)
    def course_univer(self, request, pk=None):
        try:
            university=self.get_queryset().get(pk=pk)
        except ObjectDoesNotExist:
            return Response(status=404)
        university_courses=UniversityCourse.objects.filter(
            university=university
        ).select_related("course")
        
        resp=self.get_serializer_class()([item.course for item in university_courses],many=True)

        return Response(resp.data,status=200)
    
    @action(detail=True,methods=['get'],url_path="course_stats",url_name="course-stats")
    
    def result_display(self, request, pk=None):
        try:
            university_i=self.get_queryset().get(pk=pk)
            print(university_i)
        except ObjectDoesNotExist:
            return Response(status=404)
        # dict={}
        list_i=[]
        count=0
        # for x in UniversityCourse.objects.all():
        #     print(x)
        #     if str(x).split(",")[0] == str(university_i):
        #         if str(x).split(",")[0] in dict.keys():
        #             count+=1
        #             dict[str(x).split(",")[0]]+=int(str(x).split(",")[3])
        #         else:
        #             count+=1
        #             dict.setdefault(str(x).split(",")[0],int(str(x).split(",")[3]))
        for x in UniversityCourse.objects.all():
            if str(x).split(",")[0] == str(university_i):
                    count+=1
                    list_i.append(int(str(x).split(",")[3]))
        message_result={
            "university":str(university_i),
            "total courses": count,
            "average_duration": sum(list_i)/count
        }
        return Response(message_result,status=200)
