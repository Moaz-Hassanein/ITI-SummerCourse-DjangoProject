from django.urls import path
from .views import *

urlpatterns = [
    path('',allTracks,name='alltracks'),
    path('<int:id>/',getTrackByID),
    path('update/<int:id>',updateTrack),
    path('insert/',insertTrack,name='inserttrack'),
    path('delete/<int:id>',deleteTrack),
]