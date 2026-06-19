from django.shortcuts import render
from rest_framework import viewsets, generics

from employees.models import Department, Employee
from employees.serializers import DepartmentSerializer,EmployeeSerializer
# Create your views here.
# Department View Sets
class DepartmentViewSet(viewsets.ModelViewSet):
    queryset=Department.objects.all()
    serializer_class=DepartmentSerializer 


# Generic views
# Employees 
# handles GET/POST
class EmployeeListCreateView(generics.ListCreateAPIView):
    queryset=Employee.objects.all()
    serializer_class= EmployeeSerializer

# GET one/PUT/Delete
class EmployeeDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset=Employee.objects.all()
    serializer_class= EmployeeSerializer

