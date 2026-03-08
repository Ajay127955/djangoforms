from django.shortcuts import render
from .forms import StudentForm
from .models import Student

def add_student(request):

    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            form = StudentForm()   # clear form after saving
    else:
        form = StudentForm()

    students = Student.objects.all()

    return render(request, "student_form.html", {
        "form": form,
        "students": students
    })