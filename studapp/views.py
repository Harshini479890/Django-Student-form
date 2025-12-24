from django.shortcuts import render,redirect,get_object_or_404
from .models import Student
from .forms import StudentForm

# Create your views here.
def index(request):
    return render(request,'index.html')
def students_view(request):
    students=Student.objects.all()
    return render(request,'students.html',{'students':students})
def register_student(request):
    if request.method=="POST":
        form=StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request,'success.html',{'msg':'student registered successfully.'})
    else:
        form=StudentForm()
    return render(request,'register.html',{'form':form})
def update_student(request,id):
    student=get_object_or_404(Student,id=id)
    if request.method=="POST":
        form=StudentForm(request.POST,instance=student)
        if form.is_valid():
            form.save()
            return render(request,'success.html',{'msg':'student updated successfully.'})
    else:
        form=StudentForm(instance=student)
    return render(request,'update.html',{'form':form,'student':student})
def delete_student(request,id):
    student=get_object_or_404(Student,id=id)
    if request.method=="POST":
        student.delete()
        return render(request,'success.html',{'msg':'student deleted successfully.'})
    return render(request,'confirm_delete.html',{'student':student})