from django.urls import path, include
from . import views
urlpatterns = [
   path('', views.InsertPageView, name='insertpage'),
    path('insert/', views.InsertData, name='insert'),
    path('showPage/', views.ShowData, name='showPage'),
    path('edit/<str:pk>/', views.EditPage, name='editPage'),
    path('update/<str:pk>/', views.UpdateData, name='updateData'),
    path('delete/<str:pk>/', views.DeleteData, name='deleteData'),
]
