from django.urls import path
from . import views

urlpatterns = [
   path('', views.homePage),
   path('projects/', views.projects),
   path('projects/create/', views.project_create),
   path('projects/<int:id>/', views.project_details),
   path('projects/<int:id>/edit/', views.update_project),
   path('projects/<int:id>/delete/', views.delete_project),
   path('projects/<int:project_id>/tasks/',views.ProjectTasks.as_view()),
   path('projects/<int:project_id>/create/', views.TaskCreate.as_view()),

   path('tasks/<int:task_id>/', views.TaskDetails.as_view()),
   path('tasks/<int:task_id>/edit/', views.TaskUpdate.as_view()),
   path('tasks/<int:task_id>/delete/', views.TaskDelete.as_view()),
   path('auth/sign-up/', views.SignUpView.as_view()),
]
