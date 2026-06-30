from django.shortcuts import render, redirect
from .models import Student


def home(request):
    return render(request, 'students/home.html')


def add_student(request):

    if request.method == 'POST':

        name = request.POST['name']
        age = request.POST['age']
        course = request.POST['course']
        email = request.POST['email']

        Student.objects.create(
            name=name,
            age=age,
            course=course,
            email=email
        )

        return redirect('/students/')

    return render(request, 'students/add_student.html')



def student_list(request):
    students = Student.objects.all()

    return render(
        request,
        'students/student_list.html',
        {'students': students}
    )

def edit_student(request, id):

    student = Student.objects.get(id=id)

    if request.method == 'POST':

        student.name = request.POST['name']
        student.age = request.POST['age']
        student.course = request.POST['course']
        student.email = request.POST['email']

        student.save()

        return redirect('/students/')

    return render(
        request,
        'students/edit_student.html',
        {'student': student}
    )

def delete_student(request, id):

    student = Student.objects.get(id=id)

    student.delete()

    return redirect('/students/')