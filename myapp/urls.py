from django.urls import path
from .views import TodoList,TodoCreate,TodoDetail,TodoUpdate,TodoDelete
urlpatterns = [
    path('home/', TodoList, name='TodoList'),
    path('create/', TodoCreate, name='TodoCreate'),
    path('detail/<uuid:pk>/', TodoDetail, name='TodoDetail'),
    path('update/<uuid:pk>/', TodoUpdate, name='TodoUpdate'),
    path('delete/<uuid:pk>/', TodoDelete, name='TodoDelete'),
]
