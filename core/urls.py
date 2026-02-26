from django.contrib import admin
from django.contrib.auth.views import LogoutView
from django.urls import path
from main.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', IndexView.as_view(), name='home'),
    path('tasks/<int:task_id>/update/', TaskUpdateView.as_view(), name='update'),
    path('tasks/<int:pk>/delete/', TaskDeleteView.as_view(), name='delete'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(next_page='login'), name='logout'),
]
