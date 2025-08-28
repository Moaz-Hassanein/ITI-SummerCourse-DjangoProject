from django.urls import path
from .views import *

urlpatterns = [
    path('',allTrainee,name='alltrainee'),
    path('<int:id>/',getTraineeByID),
    path('update/<int:id>',updateTrainee),
    path('insert/',insertTrainee,name='inserttrainee'),
    path('delete/<int:id>',deleteTrainee),
]