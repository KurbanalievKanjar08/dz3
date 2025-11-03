from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from settings.models import Settings

def index(request):
    site_settings = Settings.objects.first() 
    return render(request, 'index.html', {'site_settings': site_settings})
