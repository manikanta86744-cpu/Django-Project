from django.shortcuts import render
from django.http import HttpResponse

def demo(request):
    return render(request,'base.html',{'name':'Manikanta Ventrapati'})


# def add(request):

#     val1=int(request.GET['num1'])
#     val2=int(request.GET['num2'])
#     res= val1 + val2

#     return render(request,'home.html',{'Result':res})

# def greet(request):
#     say=request.POST['greet']
#     return render(request,'home.html',{'Greet':say})