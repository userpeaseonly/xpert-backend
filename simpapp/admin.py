from django.contrib import admin
from .models import ProjectRequest, CareerRequest, ProjectInquiry



admin.site.register(ProjectRequest)
admin.site.register(CareerRequest)

@admin.register(ProjectInquiry)
class ProjectInquiryAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "status", "field", "created_at")
    list_filter = ("status", "field", "created_at")
    search_fields = ("name", "title", "title_en", "title_ru", "title_uz")

    fieldsets = (
        ("Basic", {"fields": ("status", "field", "image")}),
        ("Default (fallback)", {"fields": ("name", "title", "title_description", "description")}),
        ("English", {"fields": ("name_en", "title_en", "title_description_en", "description_en")}),
        ("Русский", {"fields": ("name_ru", "title_ru", "title_description_ru", "description_ru")}),
        ("O‘zbekcha", {"fields": ("name_uz", "title_uz", "title_description_uz", "description_uz")}),
        ("Timestamps", {"fields": ("created_at", "updated_at")}),
    )
    readonly_fields = ("created_at", "updated_at")



