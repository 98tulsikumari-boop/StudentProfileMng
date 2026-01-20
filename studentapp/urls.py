from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.student_list, name='student_list'),
    path('add/', views.add_student, name='add_student'),
    
    path('<int:id>/', views.student_detail, name='student_detail'),
    # path('upload-csv/', views.upload_csv, name='upload_csv'),
]

