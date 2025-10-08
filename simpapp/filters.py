# api/filters.py
import django_filters
from django.db import models
from .models import ProjectInquiry

class ProjectInquiryFilter(django_filters.FilterSet):
    # exact filters
    status = django_filters.CharFilter(field_name="status", lookup_expr="exact")
    field = django_filters.CharFilter(field_name="field", lookup_expr="iexact")

    # date range filters
    created = django_filters.DateFromToRangeFilter(field_name="created_at")
    updated = django_filters.DateFromToRangeFilter(field_name="updated_at")

    # text search (title / description / name)
    q = django_filters.CharFilter(method="filter_q")

    def filter_q(self, queryset, name, value):
        return queryset.filter(
            models.Q(title__icontains=value)
            | models.Q(description__icontains=value)
            | models.Q(title_description__icontains=value)
            | models.Q(name__icontains=value)
        )

    class Meta:
        model = ProjectInquiry
        fields = ["status", "field", "created", "updated", "q"]
