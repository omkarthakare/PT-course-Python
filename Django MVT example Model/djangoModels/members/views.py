# from django.shortcuts import render
# from django.http import HttpResponse

# def members(request):
#     return HttpResponse("Hello World from members!")
from django.http import HttpResponse
from django.template import loader

def members(request):
    template = loader.get_template('myfirst.html')
    return HttpResponse(template.render())


# from django.shortcuts import render

# def members(request):
#     return render(request, 'members/myfirst.html')

