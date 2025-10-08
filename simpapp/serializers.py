# app/serializers.py
from rest_framework import serializers
from .models import ProjectInquiry, ProjectRequest, CareerRequest

LANG_FALLBACKS = {
    "uz": ["uz", "ru", "en", ""],
    "ru": ["ru", "uz", "en", ""],
    "en": ["en", "ru", "uz", ""],
}

def pick_lang(instance, base: str, lang: str, default_value: str = "") -> str:
    """
    base: 'title' -> tries title_uz/title_ru/title_en, falls back to base (legacy).
    """
    for code in LANG_FALLBACKS.get(lang, ["en", "ru", "uz", ""]):
        if code:
            val = getattr(instance, f"{base}_{code}", "") or ""
            if val.strip():
                return val
    # final fallback: legacy field
    return getattr(instance, base, default_value) or default_value

class ProjectInquiryLocalizedSerializer(serializers.ModelSerializer):
    name = serializers.SerializerMethodField()
    title = serializers.SerializerMethodField()
    title_description = serializers.SerializerMethodField()
    description = serializers.SerializerMethodField()
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = ProjectInquiry
        fields = [
            "id",
            "field",
            "status",
            "name",
            "title",
            "title_description",
            "description",
            "image_url",
            "created_at",
            "updated_at",
        ]

    def _lang(self) -> str:
        # 1) ?lang=uz|ru|en  2) Accept-Language  3) 'en'
        request = self.context.get("request")
        if not request:
            return "en"
        qlang = request.query_params.get("lang")
        if qlang in {"uz", "ru", "en"}:
            return qlang
        header = (request.META.get("HTTP_ACCEPT_LANGUAGE") or "").lower()
        for cand in ("uz", "ru", "en"):
            if cand in header:
                return cand
        return "en"

    def get_name(self, obj): return pick_lang(obj, "name", self._lang(), obj.name)
    def get_title(self, obj): return pick_lang(obj, "title", self._lang(), obj.title)
    def get_title_description(self, obj): return pick_lang(obj, "title_description", self._lang(), obj.title_description)
    def get_description(self, obj): return pick_lang(obj, "description", self._lang(), obj.description)

    def get_image_url(self, obj):
        req = self.context.get("request")
        if not obj.image:
            return None
        return req.build_absolute_uri(obj.image.url) if req else obj.image.url


class ProjectRequestCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProjectRequest
        fields = [
            "name",
            "email",
            "phone_number",
            "project_description",
            "interested_services",
        ]

    def validate_phone_number(self, v):
        # model already validates via RegexValidator; this is just to normalize
        return v.strip()


class CareerRequestCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = CareerRequest
        fields = ["name", "email", "phone_number", "resume"]

    def validate_resume(self, f):
        # 10 MB max
        if f.size > 10 * 1024 * 1024:
            raise serializers.ValidationError("File size exceeds 10MB.")
        allowed = {
            "application/pdf",
            "application/msword",
            "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        }
        if f.content_type not in allowed:
            raise serializers.ValidationError("Only PDF, DOC, DOCX are allowed.")
        return f
