from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Avg

from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import University, Course, UniversityCourse
from .serializers import (
    UniversitySerializer, CourseSerializer, UniversityCourseSerializer
)


class UniversityViewSet(viewsets.ModelViewSet):
    queryset = University.objects.all()
    serializer_class = UniversitySerializer

    filter_backends = [SearchFilter]
    search_fields = ["name"]  # поиск по названию университета

    # -------- /universities/{id}/courses/ --------
    @action(detail=True, methods=["get"])
    def courses(self, request, pk=None):
        university = self.get_object()
        queryset = UniversityCourse.objects.filter(university=university)

        # фильтры: ?title=Python&semester=Spring 2025
        title = request.query_params.get("title")
        semester = request.query_params.get("semester")

        if title:
            queryset = queryset.filter(course__title__icontains=title)
        if semester:
            queryset = queryset.filter(semester=semester)

        # сортировка: ?ordering=duration_weeks
        ordering = request.query_params.get("ordering")
        if ordering:
            queryset = queryset.order_by(ordering)

        serializer = UniversityCourseSerializer(queryset, many=True)
        return Response(serializer.data)

    # -------- /universities/{id}/course-stats/ --------
    @action(detail=True, methods=["get"], url_path='course-stats')
    def course_stats(self, request, pk=None):
        university = self.get_object()
        qs = UniversityCourse.objects.filter(university=university)

        total_courses = qs.count()
        avg_duration = qs.aggregate(avg=Avg("duration_weeks"))["avg"]

        return Response({
            "total_courses": total_courses,
            "average_duration": round(avg_duration, 2) if avg_duration else 0
        })


class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer

    filter_backends = [SearchFilter]
    search_fields = ["title"]  # поиск по названию курса


class UniversityCourseViewSet(viewsets.ModelViewSet):
    queryset = UniversityCourse.objects.all()
    serializer_class = UniversityCourseSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ["semester"]
    search_fields = ["course__title", "university__name"]
    ordering_fields = ["duration_weeks"]  # сортировка

# Create your views here.
