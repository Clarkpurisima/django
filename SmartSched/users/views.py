from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def users(request):
    return HttpResponse("Here are the list of users")


def signup(request):
    return render(request, "signup.html")