from django.urls import path
from .views import *

urlpatterns = [
    path('',post_view,name='post_view'),
    path('add/',add_post_view,name='add_post'),
    path('detail/<int:pk>/',post_detail,name='post_detail'),
    path('about/',about_view,name='about_view'),
    path('contact/',contact_view,name='contact_view'),
    path('add_category/',add_category_view,name='add_category'),
    path('login_page/',user_login_view,name='login'),
    path('logout_page/',logout_view,name='logout'),
    path('register/',register_view,name='register'),
    path('edit/<int:pk>/',edit_post,name='edit'),
    path('delete/<int:pk>/',delete_post,name='delete'),
]