# app/views.py
from rest_framework import viewsets, permissions, pagination, filters as drf_filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import ProjectInquiry
from .serializers import ProjectInquiryLocalizedSerializer

class DefaultPagination(pagination.PageNumberPagination):
    page_size = 12
    page_size_query_param = "page_size"
    max_page_size = 100

class ProjectInquiryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = ProjectInquiry.objects.all()
    serializer_class = ProjectInquiryLocalizedSerializer
    permission_classes = [permissions.AllowAny]
    pagination_class = DefaultPagination

    filter_backends = [DjangoFilterBackend, drf_filters.OrderingFilter, drf_filters.SearchFilter]
    filterset_fields = ["status", "field"]
    search_fields = ["title", "title_en", "title_ru", "title_uz", "name", "description", "description_en", "description_ru", "description_uz"]
    ordering_fields = ["created_at", "updated_at", "title", "name"]
    ordering = ["-created_at"]
