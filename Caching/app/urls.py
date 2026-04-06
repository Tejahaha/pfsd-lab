from django.urls import path
from . import views
urlpatterns=[
    path('',views.index,name='index'),
    path('set-session/',views.set_session,name='set_session'),
    path('clear-session/',views.clear_session,name='clear_session'),
]
