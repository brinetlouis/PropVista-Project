"""
URL configuration for PropVista project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from property import views
app_name='property'
urlpatterns = [
    path("",views.HomeView.as_view(),name='home'),
    path('signup', views.SignupView.as_view(), name='signup'),
    path('otp', views.OtpView.as_view(), name='otp'),
    path('signin', views.LoginView.as_view(), name='signin'),
    path('signout', views.LogoutView.as_view(), name='signout'),
    path('category', views.CategoryView.as_view(), name='category'),
    path('add', views.AddPropertyView.as_view(), name='add'),
    path('properties<int:i>', views.PropertyView.as_view(), name='properties'),
    path('view_property/<int:i>/', views.ViewProperty.as_view(), name='pro'),
    path('seller/<int:i>/', views.ContactSellerView.as_view(), name='seller'),
    path('mylistings', views.MyListingsView.as_view(), name='mylistings'),
    path('edit<int:pk>', views.EditPropertyView.as_view(), name='edit'),
    path('delete/<int:i>/', views.DeletePropertyView.as_view(), name='delete'),
    path('inbox/<int:i>/', views.InboxView.as_view(), name='inbox'),
    path('message/<int:i>/', views.MessageView.as_view(), name='message'),
    path('search', views.SearchView.as_view(), name='search'),
    path('support', views.SupportView.as_view(), name='support'),
]
