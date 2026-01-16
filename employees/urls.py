from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EmployeeViewSet
from .views import employee_list_view, employee_create_view

router = DefaultRouter()
router.register('employees', EmployeeViewSet, basename='employees')

urlpatterns = [
    path('', include(router.urls)),
     # HTML UI
    path('employees-ui/', employee_list_view, name='employee-list'),
    path('employees-ui/create/', employee_create_view, name='employee-create'),
]




  