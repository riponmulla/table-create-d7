from django.shortcuts import render

from myapp.models import * 

# Create your views here.

def studentpage(request):
    data1 = Studentmodel.objects.filter(department = "CSE")
    data2 = Studentmodel.objects.filter(age__gt = 18)
    context = {
        "students1": data1,
        "students2": data2,
        
        
    }
    return render (request, "studentpage.html", context)



def teacherpage(request):
    data1 = Teachermodel.objects.filter(districet="Chittagong")
    data2 = Teachermodel.objects.filter(salary__gt=50000)
    data3 = Teachermodel.objects.filter(subject="Mathematics")
    context = {
        "teachers1": data1,
        "teachers2": data2,
        "teachers3": data3
    }
    return render (request, "teacherpage.html",context)


def productpage(request):
    
    data1 = Productmodel.objects.filter(price__gt= 100 )
    data2 = Productmodel.objects.filter(catagory= "Electronics" )
    data3 = Productmodel.objects.filter(stock__gt = 10 )
    
    return render (request, "productpage.html")



def homepage(request):
    return render (request, "homepage.html")