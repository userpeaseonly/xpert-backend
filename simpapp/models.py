from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import RegexValidator

class ProjectRequest(models.Model):
    STATUS_CHOICES = [
        ('new', _('New')),
        ('in_progress', _('In Progress')),
        ('completed', _('Completed')),
    ]

    name = models.CharField(max_length=255)
    email = models.EmailField()
    phone_regex = RegexValidator(regex=r'^\+?1?\d{9,15}$')
    phone_number = models.CharField(validators=[phone_regex], max_length=20)
    project_description = models.TextField()
    interested_services = models.CharField(max_length=255)
    email_sent = models.BooleanField(default=False)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = _('Project Request')
        verbose_name_plural = _('Project Requests')

    def __str__(self):
        return f"{self.name} - {self.phone_number}"

class CareerRequest(models.Model):
    STATUS_CHOICES = [
        ('new', _('New')),
        ('in_review', _('In Review')),
        ('interviewed', _('Interviewed')),
        ('hired', _('Hired')),
        ('rejected', _('Rejected')),
    ]
    name = models.CharField(max_length=255)
    email = models.EmailField()
    phone_regex = RegexValidator(regex=r'^\+?1?\d{9,15}$')
    phone_number = models.CharField(validators=[phone_regex], max_length=20)
    resume = models.FileField(upload_to='resumes/')
    email_sent = models.BooleanField(default=False)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = _('Career Request')
        verbose_name_plural = _('Career Requests')

    def __str__(self):
        return f"{self.name} - {self.resume.name}"

class ProjectInquiry(models.Model):
    STATUS_CHOICES = [
        ('new', _('New')),
        ('contacted', _('Contacted')),
        ('closed', _('Closed')),
    ]

    field = models.CharField(max_length=255)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')

    # default (legacy) fields
    name = models.CharField(max_length=255)
    title = models.CharField(max_length=255)
    title_description = models.TextField()
    description = models.TextField()

    # NEW: localized fields
    name_en = models.CharField(max_length=255, blank=True, default='')
    name_ru = models.CharField(max_length=255, blank=True, default='')
    name_uz = models.CharField(max_length=255, blank=True, default='')

    title_en = models.CharField(max_length=255, blank=True, default='')
    title_ru = models.CharField(max_length=255, blank=True, default='')
    title_uz = models.CharField(max_length=255, blank=True, default='')

    title_description_en = models.TextField(blank=True, default='')
    title_description_ru = models.TextField(blank=True, default='')
    title_description_uz = models.TextField(blank=True, default='')

    description_en = models.TextField(blank=True, default='')
    description_ru = models.TextField(blank=True, default='')
    description_uz = models.TextField(blank=True, default='')

    image = models.ImageField(upload_to='inquiries/')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)