from django.urls import path
from . import views
urlpatterns = [
    path('login/',views.userlogin,name='userlogin'),
    path('signup/',views.usersignup,name='usersignup'),
    path('logout/',views.userlogout,name='userlogout'),
]