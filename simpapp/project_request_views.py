# app/views.py
from django.conf import settings
from django.core.mail import send_mail, BadHeaderError
from django.db import transaction
from rest_framework import status, permissions
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import ProjectRequest
from .serializers import ProjectRequestCreateSerializer

class ProjectRequestCreateView(APIView):
    permission_classes = [permissions.AllowAny]  # public form
    throttle_scope = "contact_form"  # optional if you configure throttling

    @transaction.atomic
    def post(self, request):
        serializer = ProjectRequestCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        obj: ProjectRequest = ProjectRequest.objects.create(**serializer.validated_data)

        # Build email
        subject = "New Consultation Request — Xpert Engineering"
        lines = [
            "A new consultation request has been submitted.",
            "",
            f"Name: {obj.name}",
            f"Email: {obj.email}",
            f"Phone: {obj.phone_number}",
            f"Interested services: {obj.interested_services}",
            "",
            "Project description:",
            obj.project_description or "-",
        ]
        body = "\n".join(lines)

        try:
            send_mail(
                subject=subject,
                message=body,
                from_email=getattr(settings, "DEFAULT_FROM_EMAIL", "no-reply@xpert-en.com"),
                recipient_list=["userpeaseeasy@gmail.com"],
                fail_silently=False,
            )
            obj.email_sent = True
            obj.save(update_fields=["email_sent"])
        except (BadHeaderError, Exception):
            # Persist request even if email fails; surface a 202 w/ info
            return Response(
                {"ok": True, "id": obj.id, "email_sent": False},
                status=status.HTTP_202_ACCEPTED,
            )

        return Response(
            {"ok": True, "id": obj.id, "email_sent": True},
            status=status.HTTP_201_CREATED,
        )
