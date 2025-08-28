from django.shortcuts import render
from django.http import HttpResponse
from .models import Track

# Create your views here.
def allTracks(request):
    context={}
    context['tracks']=Track.objects.all()
    #tracks=[[1,'Django'],[2,'Flask'],[3,'Devops'],[4,'Python']]
    return render(request,'track/list.html',context)#={'tracks':tracks}

def getTrackByID(request,id):
    return HttpResponse('<h1>Hello from id track</h1>')

def updateTrack(request,id):
    return HttpResponse(f'<h1>Hello from update track {id}</h1>')

def insertTrack(request):
    if request.method == 'POST':
        name = request.POST['track']
        Track.objects.create(name=name)
    return render(request,'track/insert.html')

def deleteTrack(request,id):
    return HttpResponse(f'<h1>track {id} is deleted</h1>')