from rest_framework import serializers

from employees.models import Department,Employee
# Department Serializer
class DepartmentSerializer(serializers.ModelSerializer):
    # this serializer converts Department model day into JSON  format and also allows JSON data to be converetd back into Django Objects
    # Basicaly acts like a bridge between Django model and Api response
     class Meta:
          model=Department 
          fields='__all__'
        #   include all fields from the department model

class EmployeeSerializer(serializers.ModelSerializer):
    #  Read only shows full nested department on get request
     department=DepartmentSerializer(read_only=True)
     
    #  Write only Accepts a department id integer during POST/PUT
     department_id=serializers.PrimaryKeyRelatedField(
          queryset=Department.objects.all(),
          source='department',
          write_only=True
     )

     class Meta :
          model=Employee
          fields="__all__"