"""mysite URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from django.contrib.auth import views as auth_views
from myapp import views  # Import the views from your app

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', auth_views.LoginView.as_view(template_name='myapp/login.html'), name='login'),
    path('index/', views.index, name='index'),
    path('delete/<int:id>/',views.delete_consume,name="delete"),  # Add this line to include the index view
    path('add_item/', views.add_item, name='add_item'),
    path('set_goal/', views.set_goal, name='set_goal'),
    path('food_list/', views.food_list, name='food_list'),
    path('food_delete/<int:id>/', views.delete_food, name='food_delete'),
    path('food_update/<int:id>/', views.update_food, name='food_update'),
    path('report/', views.report, name='report'),
    path('report/pdf/', views.report_pdf, name='report_pdf'),

    # Authentication URLs
    path('logout/', auth_views.LogoutView.as_view(next_page='/'), name='logout'),
    path('register/', views.register, name='register'),
]