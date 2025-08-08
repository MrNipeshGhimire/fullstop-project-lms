from django.contrib import admin
from django.urls import path
from .views import view
from .views.auth_view import RegisterView, LoginView,index,login_page,register_page



urlpatterns = [
    path('',index, name="home"),
    path('login/',login_page, name="login"),
    path('register/',register_page,name="register"),
    
    #for api
    path('register', RegisterView.as_view()),
    path('login', LoginView.as_view()),
    path('logout', view.logout_view, name="logout"),

    # Dashboard views
    path('student/', view.student_dashboard, name='student_dashboard'),
    path('instructor/', view.instructor_dashboard, name='instructor_dashboard'),
    path('change_password/', view.change_password, name='change_password'),
    # path('profile/', views.profile, name='profile'),

] 