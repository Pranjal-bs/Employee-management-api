Employee Management REST API

HabotConnect – Python Backend Developer Assessment

Introduction

This project is a RESTful Employee Management API developed using Django and Django REST Framework.
The purpose of this API is to perform CRUD (Create, Read, Update, Delete) operations on employee data in a secure and structured manner.

The API follows REST principles, implements JWT-based authentication, includes validation and error handling, and supports filtering and pagination.
All API functionality is demonstrated and tested using Postman, as required in the assessment.

Authentication

All employee endpoints are protected and require authentication.

Authentication Method

JWT (JSON Web Token) authentication

Users obtain an access token using a POST request

The token is sent in the Authorization header for all secure requests

Generate Access Token

POST

/api/token/


Request Body

{
  "username": "admin",
  "password": "your_password"
}


Response

{
  "refresh": "xxxx",
  "access": "xxxx"
}

Using Token in Postman

Go to Authorization

Select Bearer Token

Paste the access token

All secured API requests will now work

API Endpoint Demonstrations
1. Create Employee

POST /api/employees/

Valid Request

{
  "name": "Alice",
  "email": "alice@test.com",
  "department": "Engineering",
  "role": "Developer"
}


Response

Status: 201 Created

Employee successfully added

Duplicate Email Case

Sending the same email again

Status: 400 Bad Request

Email uniqueness validation error returned

2. List Employees

GET /api/employees/

Returns all employees with pagination.

Response Includes

count

next

previous

results

Pagination Example

/api/employees/?page=2


Filtering Examples

/api/employees/?department=Engineering
/api/employees/?role=Developer

3. Retrieve Single Employee

GET /api/employees/{id}/

Valid ID

/api/employees/1/


Status: 200 OK

Employee details returned

Invalid ID

/api/employees/999/


Status: 404 Not Found

4. Update Employee

PUT /api/employees/{id}/

{
  "name": "Alice Smith",
  "email": "alice@test.com",
  "department": "HR",
  "role": "Manager"
}


Response

Status: 200 OK

Updated employee data returned

5. Delete Employee

DELETE /api/employees/{id}/

DELETE /api/employees/1/


Response

Status: 204 No Content

Employee successfully deleted

Summary

This project demonstrates a complete Employee Management REST API with:

Full CRUD operations

JWT authentication for secure access

Proper HTTP status codes (201, 400, 404, 204)

Validation for required and unique fields

Filtering by department and role

Pagination support

Clean RESTful API design

Easy testing and demonstration using Postman

The implementation follows backend best practices and meets all requirements outlined in the HabotConnect assessment.

How to Run the Project
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver


API Base URL: http://127.0.0.1:8000/api/

Admin Panel: http://127.0.0.1:8000/admin/

# Team-Track
TeamTrack is a task and project management system that helps teams create projects, assign tasks, set priorities, and track progress in real time. It offers a clean, responsive interface with user authentication, making team collaboration organized, efficient, and transparent.

