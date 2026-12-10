from django.db import models


class Project(models.Model):
    name = models.CharField(max_length=80)
    description = models.TextField()
    current_project = models.BooleanField(default=False)
    priority = models.PositiveIntegerField()
    date = models.DateField()

    def __str__(self):
        return f'{self.name}'

    class Meta:
        db_table = 'project'

class Task(models.Model):
    task_name = models.CharField(max_length=80)
    description = models.TextField()
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='project_tasks')

    def __str__(self):
        return f'{self.task_name}'
    
    class Meta:
        db_table = 'task'
