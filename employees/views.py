from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Employee
from .serializers import EmployeeSerializer
from .pagination import EmployeePagination
from django.shortcuts import render, redirect
from .models import Employee


def employee_list_view(request):
    employees = Employee.objects.all()
    return render(request, 'employees/employee_list.html', {
        'employees': employees
    })

def employee_create_view(request):
    if request.method == "POST":
        Employee.objects.create(
            name=request.POST.get('name'),
            email=request.POST.get('email'),
            department=request.POST.get('department'),
            role=request.POST.get('role')
        )
        return redirect('employee-list')

    return render(request, 'employees/employee_form.html')

class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    permission_classes = [IsAuthenticated]
    pagination_class = EmployeePagination

    def destroy(self, request, *args, **kwargs):
        employee = self.get_object()
        employee.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    def get_queryset(self):
        queryset = Employee.objects.all()
        department = self.request.query_params.get('department')
        role = self.request.query_params.get('role')

        if department:
            queryset = queryset.filter(department__iexact=department)

        if role:
            queryset = queryset.filter(role__iexact=role)

        return queryset
