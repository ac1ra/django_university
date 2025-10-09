from rest_framework import serializers
from .models import University, UniversityCourse, Course

class UniversityCourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = UniversityCourse
        read_only_fields = ["id"]
        fields = [
            "id",
            "semester",
            "duration_weeks"
        ]


class CourseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Course
        read_only_fields = ["id"]
        fields = [
            "id",
            "title",
            "description"
        ]


class UniversitySerializer(serializers.ModelSerializer):

    universities = UniversityCourseSerializer(many=True)
    courses = UniversityCourseSerializer(many=True, read_only=True)

    class Meta:
        model = University
        read_only_fields = ["id"]
        fields = [
            "id",
            "name",
            "universities",
            "courses"
        ]

    def create(self, validated_data):
        universities = validated_data.pop("universities")
        university = super(UniversitySerializer, self).create(validated_data)
        UniversityCourse.objects.bulk_create(
            [UniversityCourse(**item, university=university) for item in universities])
        return university
    
    def create(self, validated_data):
        courses = validated_data.pop("courses")
        course = super(CourseSerializer, self).create(validated_data)
        UniversityCourse.objects.bulk_create(
            [UniversityCourse(**item, course=course) for item in courses])
        return course
