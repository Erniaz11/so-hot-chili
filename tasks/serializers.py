from rest_framework import serializers
from .models import TaskList, Task

class TaskListSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = TaskList
        fields = ('id', 'title', 'created_at', 'owner')


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = (
            'id', 'title', 'description', 'deadline', 
            'priority', 'status', 'created_at', 'updated_at', 'task_list'
        )
        read_only_fields = ('task_list',)