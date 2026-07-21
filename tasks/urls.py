from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TaskListListCreateView, TaskListDetailView, TaskViewSet

router = DefaultRouter()
# Стандартный роутер для прямого обращения к задачам (если необходимо)
router.register(r'tasks', TaskViewSet, basename='task')

urlpatterns = [
    # Task Lists (GenericAPIView + Mixins)
    path('task-lists/', TaskListListCreateView.as_view(), name='tasklist-list'),
    path('task-lists/<int:pk>/', TaskListDetailView.as_view(), name='tasklist-detail'),

    # Вложенные URL для задач внутри списков
    path('task-lists/<int:task_list_pk>/tasks/', TaskViewSet.as_view({
        'get': 'list',
        'post': 'create'
    }), name='task-list-tasks'),
    path('task-lists/<int:task_list_pk>/tasks/<int:pk>/', TaskViewSet.as_view({
        'get': 'retrieve',
        'put': 'update',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='task-list-tasks-detail'),

    path('', include(router.urls)),
]