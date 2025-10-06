from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings

@shared_task
def send_new_job_email(emails, job_title):
    subject = "New Job Alert!"
    message = f"A new job '{job_title}' has been posted. Please check the dashboard for details."
    from_email = settings.DEFAULT_FROM_EMAIL

    send_mail(subject, message, from_email, emails)
    return f"Email sent to {len(emails)} technicians for job: {job_title}"
