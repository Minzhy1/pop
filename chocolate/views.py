from django.shortcuts import render, HttpResponse

# Create your views here.
def onepage(request):
    return render(request, 'osn.html')