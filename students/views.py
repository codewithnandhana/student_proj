from django.shortcuts import render,redirect
from .models import Student
# Create your views here.
def student_list(request):
    if request.method=='POST':
        name=request.POST.get('name')
        department=request.POST.get('department')
        age=request.POST.get('age')
        email=request.POST.get('email')
        
        Student.objects.create(
            name=name,department=department,age=age,email=email
        )
        return redirect('student_list')


    students=Student.objects.all()
    return render(request,'student_list.html',{'students':students})


def edit_student(request,id):
    student=Student.objects.get(id=id)
    if request.method=='POST':
      student.name=request.POST.get('name')
      student.department=request.POST.get('department')
      student.age=request.POST.get('age')
      student.email=request.POST.get('email')
      student.save()
      return redirect('student_list')

    return render(request,'edit_student.html',{'student':student})

def delete_student(request,id):
    student=Student.objects.get(id=id)
    student.delete()
    return redirect('student_list')
