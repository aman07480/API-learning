from django.shortcuts import render

# Create your views here.
from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from rest_framework import status
from Employee_app.models import Employee
from Employee_app.serializer import EmployeeSerializer

class EmployeeAPIView(GenericAPIView):
    def get(self, request):
        try:
            employee=Employee.objects.all()
            if not Employee:
                return Response({"msg":"No data found"}, status=status.HTTP_404_NOT_FOUND)
            serializer=EmployeeSerializer(employee, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"msg":str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        


class EmployeeDetailsAPIView(GenericAPIView):
    def get(self, request, id):
        try:
            queryset=Employee.objects.get(id=id)
            if not queryset:
                return Response({"msg":"No data found"}, status=status.HTTP_404_NOT_FOUND)
            serializer=EmployeeSerializer(queryset)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"msg":str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
class EmployeeDesignationAPIView(GenericAPIView):
    def get(self, request, Designation):
        try:
            queryset=Employee.objects.filter(Designation=Designation)
            if not queryset:
                return Response({"msg":"No data found"}, status=status.HTTP_404_NOT_FOUND)
            serializer=EmployeeSerializer(queryset, many=True)
            return Response(serializer.data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({"msg":str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        
        