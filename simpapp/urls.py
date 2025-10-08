# app/urls.py
from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import ProjectInquiryViewSet
from .project_request_views import ProjectRequestCreateView
from .career_request_views import CareerRequestCreateView

router = DefaultRouter()
router.register(r"project-inquiries", ProjectInquiryViewSet, basename="project-inquiries")
urlpatterns = router.urls

urlpatterns += [
    path("project-requests/", ProjectRequestCreateView.as_view(), name="project-requests-create"),
    path("career-requests/", CareerRequestCreateView.as_view(), name="career-requests-create"),
]