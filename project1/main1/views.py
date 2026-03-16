from django.http import HttpResponse
from django.shortcuts import render


def index(request):
    return HttpResponse('Hello')

def home(request):
    posts=[
        {
            "title":"First blog post",
            "content":"This is my first django blog post."
        },
        {
            "title":"Learning django",
            "content":"Django makes web development easy"
        }

    ]
    return render(request,'home.html',{"posts":posts})

def about(request):
    return render(request,'about.html')

