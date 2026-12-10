from django.shortcuts import render, redirect
from .models import Project, Task
from .forms import ProjectForm, TaskForm
from django.views.generic import ListView, CreateView, DetailView, UpdateView, DeleteView
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin




def homePage(request):
    return render(request, 'homepage.html')

@login_required
def projects(request):
    all_project = Project.objects.all()
    return render(request, 'project_list.html', {'projects': all_project})

@login_required
def project_details(request, id):
    foundProject = Project.objects.get(id=id)
    return render(request, 'project_details.html', {'project': foundProject})

@login_required
def project_create(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/projects')
    form = ProjectForm()
    return render(request, 'project_form.html', {'form': form})

@login_required
def update_project(request, id):
    project = Project.objects.get(id=id)
    if request.method == 'POST':
        form = ProjectForm(request.POST, instance=project)
        if form.is_valid():
            form.save()
            return redirect('/projects')
    form = ProjectForm(instance=project)
    return render(request, 'project_form.html', {'form': form})

@login_required
def delete_project(request, id):
    project = Project.objects.get(id=id)
    project.delete()
    return redirect('/projects')


########################

# def task_list(request, project_id):
#     all_tasks = Task.objects.filter(project_id=project_id)
#     return render(request, 'task_list.html', {'tasks': all_tasks})

class ProjectTasks(LoginRequiredMixin, ListView):
    model = Task
    template_name = 'task_list.html'
    context_object_name = 'tasks'
    

    def get_queryset(self):

        return Task.objects.filter(project=self.kwargs['project_id'])
    
class TaskCreate(LoginRequiredMixin, CreateView):
    model = Task
    template_name = 'create_task.html'
    form_class = TaskForm

    def get_success_url(self):
        return f'/projects/{self.object.project_id}/tasks'

class TaskDetails(LoginRequiredMixin, DetailView):
    model = Task
    template_name = 'task_details.html'
    context_object_name = 'task'
    pk_url_kwarg = 'task_id'

class TaskUpdate(LoginRequiredMixin, UpdateView):
    model = Task
    template_name = 'create_task.html'
    form_class = TaskForm
    pk_url_kwarg = 'task_id'

    def get_success_url(self):
        return f'/tasks/{self.object.id}'


class TaskDelete(LoginRequiredMixin, DeleteView):
    model = Task
    pk_url_kwarg = 'task_id'

    def get_success_url(self):
        return f'/projects/{self.object.project.id}/tasks'



from django.contrib.auth.forms import UserCreationForm


class SignUpView(CreateView):
    template_name = "registration/signup.html"
    form_class = UserCreationForm
    success_url = "/auth/login"  # or your home
