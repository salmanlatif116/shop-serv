import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "shop_serv.settings.base")

app = Celery("shop_serv")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()
