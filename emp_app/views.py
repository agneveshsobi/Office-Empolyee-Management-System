from django.shortcuts import render, redirect
from.models import Employee,Role,Department
from datetime import datetime
from django.http import HttpResponse
from django.contrib import messages
from django.db.models import Q



# Create your views here.
def index(request):
    return render(request,'index.html')

def all_emp(request):
    emps=Employee.objects.all()
    context = {
        'emps':emps
    }
    print(context)
    return render(request,'all_emp.html',context)

def add_emp(request):
    if request.method == 'POST':
        first_name=request.POST['first_name']
        last_name=request.POST['last_name']
        salary=int(request.POST['salary'])
        bonus=int(request.POST['bonus'])
        phone=int(request.POST['phone'])
        dept=int(request.POST['dept'])
        role=int(request.POST['role'])
        new_emp=Employee(first_name=first_name,last_name=last_name,salary=salary,bonus=bonus,phone=phone,dept_id=dept,role_id=role,hire_date=datetime.now())
        new_emp.save()
        return HttpResponse('Employee added successfully')
    elif request.method=='GET':
        return render(request,'add_emp.html')
     
    else:
        print('get') 
    
    
    return render(request,'add_emp.html')

def remove_emp(request, emp_id=None):
    if emp_id:
        try:
            emp = Employee.objects.get(id=emp_id)
            emp_name = f"{emp.first_name} {emp.last_name}"
            emp.delete()
            return HttpResponse(f"Employee {emp_name} removed successfully!")
        except Employee.DoesNotExist:
            return HttpResponse("Employee not found!")

    emps = Employee.objects.all()
    return render(request, 'remove_emp.html', {'emps': emps})



def filter_emp(request):
    if request.method == 'POST':
        name = request.POST.get('first_name')
        dept = request.POST.get('dept')
        role = request.POST.get('role')

        emps = Employee.objects.all()

        if name:
            emps = emps.filter(
                Q(first_name__icontains=name) |
                Q(last_name__icontains=name)
            )
        if dept:
            emps = emps.filter(dept__name__icontains=dept)
        if role:
            emps = emps.filter(role__name__icontains=role)

        return render(request, 'all_emp.html', {'emps': emps})

    elif request.method == 'GET':
        return render(request, 'filter_emp.html')


    
