from django.contrib import admin
from django.urls import path
from Employee_app.views import EmployeeAPIView, EmployeeDetailsAPIView, EmployeeDesignationAPIView

urlpatterns = [
    path('employee_API_View/', EmployeeAPIView.as_view(),name='employee-api-view' ),
    path('employee_details_API_View/<int:id>/', EmployeeDetailsAPIView.as_view(),name='employee-details-api-view' ),
    path('employee_designation_API_View/<str:Designation>/', EmployeeDesignationAPIView.as_view(),name='employee-designation-api-view' ),

]
