from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def index(request):
    return render(request, 'aiymka/index.html')


def about(request):
    return render(request, 'aiymka/about.html')
def projects(request):
    return render(request, 'aiymka/projects.html')

def info(request):
    ip = request.META.get('REMOTE_ADDR')
    user_agent = request.META.get('HTTP_USER_AGENT')
    response_text = f""" <h1>Техникалық парқша</h1> """
    return HttpResponse(f"IP: {ip}<br>Browser: {user_agent}")
def photo_detail(request, photo_id):
    return HttpResponse(f"Photo: {photo_id}")