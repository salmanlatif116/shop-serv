from django.db import models
import uuid
from django.utils.translation import gettext_lazy as _
from apps.users.models import User


class JobModel(models.Model):
    JOB_STATUS = (
        ("pending", "Pending"),
        ("accepted", "Accespted"),
        ("canceled", "Canceled"),
        ("completed", "Completed"),
    )
    PRIORITY_TAGS = (
        ("low_priority", "Low Prioority"),
        ("medium_priority", "Medium Prioority"),
        ("high_priority", "High Prioority")
    )
    pkid = models.AutoField(primary_key=True, editable=False)
    id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="jobs")
    title = models.CharField(max_length=255, verbose_name=_("Job title"))
    description = models.TextField(verbose_name=_("Job description"))
    status = models.CharField(max_length=20, choices=JOB_STATUS, default="pending")
    priority_tag = models.CharField(max_length=20, choices=PRIORITY_TAGS)
    price = models.DecimalField(max_digits=100, decimal_places=2, verbose_name=(_("Price for the job")))
    time = models.DecimalField(max_digits=6, decimal_places=2, verbose_name=(_("Time for the job")))
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    ended_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.title} ({self.status})"
