from django.shortcuts import render, get_object_or_404 
from django.http import HttpRequest, HttpResponse, JsonResponse 
from django.db.models import QuerySet 
from .models import Student 
from django.template.loader import render_to_string 

import csv, io

# Create your views here.
def student_list(request: HttpRequest) -> HttpResponse:
    students: QuerySet = Student.objects.all()
    return render(request, "student/student_list.html", {"students": students})

def add_student(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        student_name = request.POST.get("student_name")
        student_email = request.POST.get("student_email")
        student_age = request.POST.get("student_age")
        profile_image = request.FILES.get("profile_image")

        # Validation
        if student_name and student_email:
            # Uniqueness check
            if not Student.objects.filter(name=student_name, email=student_email).exists():
                Student.objects.create(name=student_name, email=student_email, age=student_age, profile_image=profile_image)
                students: QuerySet = Student.objects.all()

                # Get the last created student
                last_student = Student.objects.latest('id')
                
                # Converting HTML to String
                html_string = render_to_string("partial/student_rows.html", {"students": students}, request=request)

                profile_image_url = request.build_absolute_uri(last_student.profile_image.url) if last_student.profile_image else ""
                return JsonResponse({
                    "students": html_string,
                    "image": profile_image_url, 
                    "message": "Student added successfully!"},
                    status=201)

            else:
                return JsonResponse({"message": "Student already exists"}, status=400)
        else:
            return JsonResponse({"message": "Student name and email are required"}, status=400)
    
    # GET request - render the form
    return render(request, "student/add_student.html")

def student_detail(request: HttpRequest, id: int) -> HttpResponse:
    student = get_object_or_404(Student, id=id)
    return render(request, "student/student_detail.html", {"student": student})


