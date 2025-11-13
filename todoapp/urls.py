from django.urls import path
from .views import *
urlpatterns=[
    path('',display_task,name='display'),
    path('update/<int:id>',update,name='update'),
    path('delete/<int:id>',delete,name='delete')
]