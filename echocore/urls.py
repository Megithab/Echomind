from django.urls import path
from . import views

app_name = 'echocore'
urlpatterns = [
    path('', views.post_list, name='post_list'),
    path('new/', views.post_create, name='post_create'),
    path('<uuid:pk>/', views.post_detail, name='post_detail'),
    path('<uuid:pk>/edit/', views.post_update, name='post_update'),
    path('<uuid:pk>/delete/', views.post_delete, name='post_delete'),
    path('<uuid:pk>/comment/', views.add_comment, name='add_comment'),
]