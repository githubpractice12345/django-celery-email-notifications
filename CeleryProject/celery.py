import os
from celery import Celery

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'CeleryProject.settings') #you can find this on manage.py , this is django settings avilable to celery processors.

app = Celery('CeleryProject')   #creating the celery app objeve and passing our project name.

app.config_from_object('django.conf:settings', namespace='CELERY') #this says celery whatever configurations in settings.py prefix by CELERY are clery settings.

app.autodiscover_tasks()   #celery will autodiscover all tasks from all the apps that are registered in settings.py

