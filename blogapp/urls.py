from django.urls import path

from . import views


urlpatterns = [
    path('category/', views.categories, name='category'),
    path('category/create', views.category_create, name='category_create'),
    path('category/edit/<str:slug>', views.category_edit, name='category_edit'),
    # path('category/<int:category_id>/delete', views.category_delete, name='category_delete'),
    path('category/<str:slug>', views.category_detail, name='category_detail'),
    
    path('postlist/', views.post_list, name='post_list'),
    path('post/create', views.post_create, name='post_create'),
    path('post/edit/<str:slug>', views.post_edit, name='post_edit'),
    # path('post/<int:post_id>/delete', views.post_delete, name='post_delete'),
    path('post/<str:slug>', views.post_detail, name='post_detail'),
    
]