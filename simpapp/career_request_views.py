# app/views.py
from django.conf import settings
from django.core.mail import EmailMessage, BadHeaderError
from django.db import transaction
from rest_framework import status, permissions
from rest_framework.parsers import MultiPartParser, FormParser
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import CareerRequestCreateSerializer
from .models import CareerRequest

class CareerRequestCreateView(APIView):
    permission_classes = [permissions.AllowAny]
    parser_classes = [MultiPartParser, FormParser]
    throttle_scope = "career_form"  # optional, see settings

    @transaction.atomic
    def post(self, request):
        serializer = CareerRequestCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        obj: CareerRequest = CareerRequest.objects.create(**serializer.validated_data)

        subject = "New Career Application — Xpert Engineering"
        body_lines = [
            "A new career application has been submitted.",
            "",
            f"Name: {obj.name}",
            f"Email: {obj.email}",
            f"Phone: {obj.phone_number}",
            f"Resume: {obj.resume.name}",
        ]
        body = "\n".join(body_lines)

        email = EmailMessage(
            subject=subject,
            body=body,
            from_email=getattr(settings, "DEFAULT_FROM_EMAIL", "no-reply@xpert-en.com"),
            to=["userpeaseonly@gmail.com"],
        )
        # Attach the uploaded resume to the notification
        try:
            if obj.resume and obj.resume.path:
                with open(obj.resume.path, "rb") as fh:
                    email.attach(obj.resume.name, fh.read())
            email.send(fail_silently=False)
            obj.email_sent = True
            obj.save(update_fields=["email_sent"])
        except (BadHeaderError, Exception):
            return Response({"ok": True, "id": obj.id, "email_sent": False}, status=status.HTTP_202_ACCEPTED)

        return Response({"ok": True, "id": obj.id, "email_sent": True}, status=status.HTTP_201_CREATED)
