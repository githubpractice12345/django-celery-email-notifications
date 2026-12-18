from .celery import app as celery_app

#this will load up the celery app once the django starts
__all__ = ('celery_app',) #A , defines a single element tuple although can we use list but not string so use comma if it is single element else it will be string.
