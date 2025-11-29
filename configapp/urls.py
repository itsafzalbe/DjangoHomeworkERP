from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomeStudents.as_view(), name='home'),

    # Students
    path('student/<int:pk>/', views.ViewStudent.as_view(), name='view_student'),
    path('student/add/', views.CreateStudent.as_view(), name='create_student'),
    path('student/update/<int:pk>/', views.UpdateStudent.as_view(), name='update_student'),
    path('student/delete/<int:pk>/', views.DeleteStudent.as_view(), name='delete_student'),

    # Students by Group
    path('group/<int:pk>/students/', views.StudentsByGroup.as_view(), name='students_by_group'),

    # Groups
    path('group/<int:pk>/', views.ViewGroup.as_view(), name='view_group'),
    path('group/add/', views.CreateGroup.as_view(), name='create_group'),
    path('group/update/<int:pk>/', views.UpdateGroup.as_view(), name='update_group'),
    path('group/delete/<int:pk>/', views.DeleteGroup.as_view(), name='delete_group'),
    path('group/<int:pk>/enter/', views.EnterGroup.as_view(), name='enter_group'), 

    # Universities (OTMs)
    path('otm/<int:pk>/', views.ViewOTM.as_view(), name='view_otm'),
    path('otm/add/', views.CreateOTM.as_view(), name='create_otm'),
    path('otm/update/<int:pk>/', views.UpdateOTM.as_view(), name='update_otm'),
    path('otm/delete/<int:pk>/', views.DeleteOTM.as_view(), name='delete_otm'),
    path('otm/<int:pk>/enter/', views.EnterUniversity.as_view(), name='enter_university'),
]