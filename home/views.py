from datetime import datetime
from multiprocessing import context

from django.shortcuts import render

from home.models import Contact

# Create your views here.
def index(request):
    context = {
        "variable1":"This is sent from views.py",
        "variable2":"This is also sent from views.py"
    }
    return render(request, 'index.html', context)

    # return HttpResponse("This is homepage")
def about(request):
    return render(request, 'about.html')

def services(request):
    return render(request, 'services.html')
def contact(request):
    success = False
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        desc = request.POST.get('desc')
        contact = Contact(name=name, email=email, phone=phone, desc=desc, date=datetime.today())
        contact.save()
        success = True
    return render(request, 'contact.html', {'success': success})

    #return HttpResponse("This is contact page")