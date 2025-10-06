from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import JobModel
from .tasks import send_new_job_email
from apps.users.models import User 

@receiver(post_save, sender=JobModel)
def job_created_signal(sender, instance, created, **kwargs):
    if created:
        technicians = User.objects.filter(role="technician").values_list('email', flat=True)
        emails = list(technicians)
        job_title = instance.title
        send_new_job_email.delay(emails, job_title)
