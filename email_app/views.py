import json
import re

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from . import views_util


def home(request):
    # return HttpResponse("Hello from Open Avenues Build Project!!!")
    return render(request, 'email_app/home.html')

# API url
@csrf_exempt # To disable CSRF protection for this view (use with caution)
def auto_reply_email(request):
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            # get the user input from json, key is paragraph
            user_input = data.get('paragraph', '')
            # Extract the sender's name and receiver's name
            receiver_name = views_util.extract_receiver_name(user_input)
            sender_name = views_util.extract_sender_name(user_input)

            if sender_name and receiver_name:
                reply_message = f"Hi {sender_name}, \n\n Thanks for your email. I will get back to you soon. \n\n Best, {receiver_name}."
            else:
                print(f"Missing sender or receiver name {sender_name}, {receiver_name}")
                reply_message = "Hi there, thanks for your email. I will get back to you soon."

            return JsonResponse(
                {
                    'reply': reply_message,
                    'status': 'success',
                    'receiver_name': receiver_name,
                    'sender_name': sender_name
                }
            )

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON format', 'status': 'failure'}, status = 400)
    else:
        return JsonResponse({'error': 'Only POST requests allowed', 'status': 'failure'}, status = 400)