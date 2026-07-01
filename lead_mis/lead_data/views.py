from django.shortcuts import render,redirect
from .models import Data
from core.tasks import print_message
from django.conf import settings
# Create your views here.
def home(request):
    # print_message.delay()
    print(settings.DEBUG,"Debug")
    print("Ritik")
    if request.method == 'POST':
        name=request.POST.get('name')
        phone=request.POST.get('phone')
        email=request.POST.get('email')
        message=request.POST.get('message')
        if not message:
            message=" "
        if name and phone and email :
            data=Data(name=name,email=email,phone=phone,message=message)
            data.save()
            return redirect('thankyou')
    return render(request,'home.html',{'data':settings.DEBUG})

def thankyou(request):
    return render(request,'thankyou.html')