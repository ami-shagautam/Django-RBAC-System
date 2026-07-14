from django.urls import path
from . import views
from .views import loginAPIView,GroupAPIView,UserAPIView,AssignGroupAPIView,AssignPermissionAPIView

urlpatterns = [
    path('Login/', views.loginAPIView.as_view(), name='login'),
    path('group/',views.GroupAPIView.as_view(),name='group'),
    path('user/',views.UserAPIView.as_view(),name='user'),
    path('staffgroup/',views.AssignGroupAPIView.as_view(),name='staffgroup'),
    path('permission/',views.permissionAPIView.as_view(),name='permission'),
    path('assign-permission/', views.AssignPermissionAPIView.as_view(), name='assign-permission'),
    path('manage-employee/', views.EmployeeAPIView.as_view(), name='manage-employee'),
    path('approve-leave/', views.ApproveLeaveAPIView.as_view(), name='approve-leave'),
    path('view-salary/', views.ViewSalaryAPIView.as_view(), name='view-salary'),
]