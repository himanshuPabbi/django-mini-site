from django.http import HttpResponse

def home(request):
    return HttpResponse("<h1>Welcome to MySite!</h1><p>This is the home page.</p>")

def about(request):
    return HttpResponse("<h1>About Us</h1><p>This is a simple Django website.</p>")

