from django.shortcuts import render
from django.http import HttpResponse
# from django.core.mail import send_mail
from .tasks import send_welcome_email
# Create your views here.

def home(request):
    return render(request, 'emailer/home.html')

def send_bulk_emails(request):
    recipients = [f"users{i}@example.com" for i in range(1,11)] #10 fake recipents

    for email in recipients:
        # print('sending to: ', email)
        # send_mail(
        #     subject="Welcome!",
        #     message="Thanks for signing up.",
        #     from_email=None,
        #     recipient_list=[email],
        # )

        #sending the task to celery i.e email to a function that handle i.e send_welcome_email function on celery.py 
        send_welcome_email.delay(email)


    return render(request, 'emailer/success.html', {'count': len(recipients)})

