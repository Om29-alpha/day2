from django.http import HttpResponse


# def index(request):

#     return HttpResponse("<h1> hello </h1>") 

# def about(request):

#     return HttpResponse(" about hello") 

# from django.http import HttpResponse

# def omkar(request):
#     return HttpResponse(
#         '<h1>Code With Harry</h1>'
#         '<a href="https://www.codewithharry.com/courses/the-ultimate-job-ready-data-science-course?gad_source=1&gad_campaignid=22796777913&gbraid=0AAAAAqQsM_1-kvELDrAnWXd8GwAgAV3EI&gclid=Cj0KCQjwqebEBhD9ARIsAFZMbfyH6QBUWoOkfQxndPiBm93jCHqVl_ec6-ciCwKw4mRDu1rZiNS0fIQaAk96EALw_wcB">'
#         'Visit Code With Harry'
#         '</a>'

#         '<h1>Code With Harry</h1>'
#         '<a href="https://www.codewithharry.com/courses/the-ultimate-job-ready-data-science-course?gad_source=1&gad_campaignid=22796777913&gbraid=0AAAAAqQsM_1-kvELDrAnWXd8GwAgAV3EI&gclid=Cj0KCQjwqebEBhD9ARIsAFZMbfyH6QBUWoOkfQxndPiBm93jCHqVl_ec6-ciCwKw4mRDu1rZiNS0fIQaAk96EALw_wcB">'
#         'Visit Code With Harry'
#         '</a>'

        
#         '<h1>Code With Harry</h1>'
#         '<a href="https://www.codewithharry.com/courses/the-ultimate-job-ready-data-science-course?gad_source=1&gad_campaignid=22796777913&gbraid=0AAAAAqQsM_1-kvELDrAnWXd8GwAgAV3EI&gclid=Cj0KCQjwqebEBhD9ARIsAFZMbfyH6QBUWoOkfQxndPiBm93jCHqVl_ec6-ciCwKw4mRDu1rZiNS0fIQaAk96EALw_wcB">'
#         'Visit Code With Harry'
#         '</a>'




#     )


from django.http import HttpResponse
from django.shortcuts import render

def index(request):
    return render(request, 'index.html')


    return HttpResponse("home")

from django.http import HttpResponse

def removepunc(request):
    print(request.GET.get('text','default'))
    return HttpResponse("remove punc")


def capfirst(request):
    return HttpResponse("capitalize first")



def remove(request):
    return HttpResponse("remove <a href='/'>back</a>")
