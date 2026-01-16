from django.contrib.auth.models import User
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Employee

class EmployeeAPITestCase(APITestCase):

    def setUp(self):
        # Create user
        self.user = User.objects.create_user(
            username='testuser',
            password='testpass123'
        )

        # Force authenticate (works with JWT too)
        self.client.force_authenticate(user=self.user)

        self.employee_data = {
            "name": "Pranjal",
            "email": "pranjal@test.com",
            "department": "Engineering",
            "role": "Developer"
        }

    def test_create_employee(self):
        response = self.client.post(
            "/api/employees/",
            self.employee_data,
            format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_duplicate_email_not_allowed(self):
        Employee.objects.create(**self.employee_data)

        response = self.client.post(
            "/api/employees/",
            self.employee_data,
            format="json"
        )
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_get_employee_list(self):
        Employee.objects.create(**self.employee_data)

        response = self.client.get("/api/employees/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_delete_employee(self):
        employee = Employee.objects.create(**self.employee_data)

        response = self.client.delete(f"/api/employees/{employee.id}/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
