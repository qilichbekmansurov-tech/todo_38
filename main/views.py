from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.template.context_processors import request
from django.views import View
from .models import Task

class IndexView(View):
    def get(self,request):
        if request.user.is_authenticated:
            tasks = Task.objects.filter(user=request.user )

            context = {'tasks': tasks}
            return render(request,'index.html', context)
        else:
            return redirect('login')

    def post(self, request):
        if request.user.is_authenticated:
            Task.objects.create(
                title=request.POST.get('title'),
                details=request.POST.get('details', ''),  # 🔥 MUHIM
                status=request.POST.get('status'),
                deadline=request.POST.get('deadline') or None,
                user=request.user,
            )
            return redirect('home')
        else:
            return redirect('login')


class TaskUpdateView(View):
    def get(self,request,task_id):
        if request.user.is_authenticated:
            task = get_object_or_404(Task, pk=task_id, user=request.user)
            context = {'task': task}
            return render(request, 'task-update.html',context)
        else:
            return redirect('login')



class TaskDeleteView(View):
    def post(self, request, pk):
        task = get_object_or_404(Task, pk=pk)
        task.delete()
        return redirect('home')



class RegisterView(View):
    def get(self, request):
        return render(request, 'register.html')

    def post(self, request):
        if request.POST.get('password') == request.POST.get('password-repeat'):
             if request.POST.get('username') not in User.objects.values_list('username', flat=True):
                user = User.objects.create_user(
                    username=request.POST['username'],
                    password=request.POST['password']
                )
                login(request, user)
                return redirect('home')
             else:
                return redirect('/login/')
        return redirect('register')

class LoginView(View):
    def get(self, request):
        return render(request, 'login.html')

    def post(self, request):
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password'],
        )

        if user:
            login(request, user)
            return redirect('home')
        return redirect('login')
def logout_view(request):
    logout(request)
    return redirect('login')