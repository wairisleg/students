from django.urls import path
from . import views

from django.contrib.auth import views as auth_views 

from django.urls import path 

from students import views 

urlpatterns = [
    path('', views.news_list, name='news_list'),
    path('<int:pk>/', views.news_detail, name='news_detail'),
    path('add/', views.edit_news, name='add_news'),
    path('<int:pk>/edit/', views.edit_news, name='edit_news'),
    path('<int:pk>/delete/', views.delete_news, name='delete_news'),
    path('filter/', views.filter_news, name='filter_news'), 
    
    path('prof_list/', views.prof_list, name='prof_list'),

    path("register/", views.register, name="register"),
    path("login/", auth_views.LoginView.as_view(template_name="students/login.html"), name="login"),
    path("logout/", auth_views.LogoutView.as_view(next_page="login"), name="logout"),

]
