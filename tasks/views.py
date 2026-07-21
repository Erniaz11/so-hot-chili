from django.shortcuts import render
from rest_framework import generics, mixins, viewsets
from rest_framework.exceptions import PermissionDenied, NotFound
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import TaskList, Task
from .serializers import TaskListSerializer, TaskSerializer
from .permissions import IsOwner
from .paginations import CustomPagination

# --- TaskList (GenericAPIView + Mixins) ---

class TaskListListCreateView(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    serializer_class = TaskListSerializer
    pagination_class = CustomPagination
    permission_classes = [IsOwner]

    def get_queryset(self):
        return TaskList.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)


class TaskListDetailView(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, 
                         mixins.DestroyModelMixin, generics.GenericAPIView):
    serializer_class = TaskListSerializer
    permission_classes = [IsOwner]

    def get_queryset(self):
        return TaskList.objects.filter(owner=self.request.user)

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)


# --- Task (ModelViewSet) ---

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    pagination_class = CustomPagination
    permission_classes = [IsOwner]
    
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['status', 'priority', 'deadline']
    search_fields = ['title']
    ordering_fields = ['deadline', 'created_at']

    def get_task_list(self):
        task_list_id = self.kwargs.get('task_list_pk')
        try:
            task_list = TaskList.objects.get(pk=task_list_id)
        except TaskList.DoesNotExist:
            raise NotFound("Список задач не найден.")
            
        if task_list.owner != self.request.user:
            raise PermissionDenied("У вас нет доступа к этому списку задач.")
        return task_list

    def get_queryset(self):
        if 'task_list_pk' in self.kwargs:
            task_list = self.get_task_list()
            return Task.objects.filter(task_list=task_list)
        return Task.objects.filter(task_list__owner=self.request.user)

    def perform_create(self, serializer):
        task_list = self.get_task_list()
        serializer.save(task_list=task_list)
