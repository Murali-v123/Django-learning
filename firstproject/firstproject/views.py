from django.http import HttpResponse
from django.shortcuts import render


def index(request):
    # params={"name":"murali","place":"usa"}
    return render(request, "index.html")
    # return HttpResponse("Hii helllo")


def index1(request):
    return render(request, "index1.html")


def hello(request):
    text = request.GET.get("text", "defult")
    print(text)
    return HttpResponse("Hey haiiii kaise hey <a href='/'>back</a>")


def reverse(request):
    return HttpResponse("go back <a href='/'>back</a>")


def analyze(request):
    removetext = request.GET.get("removepunc", "off")
    toupper=request.GET.get("touppercase","off")
    newline=request.GET.get("newline","off")
    djtext = request.GET.get("text", "default")
    if removetext == "on":
        punctutations = """!()-{}[];:"'/,?|@#$%^&*"""
        analyzed = ""
        for char in djtext:
            if char not in punctutations:
                analyzed = analyzed + char

        params = {"purpose": "Analyzed text", "analyzed_text": analyzed}
        return render(request, "analyze.html", params)    
    elif toupper== "on":
        analyzed = djtext.upper()
        params = {"purpose": "Made it Uppercase", "analyzed_text": analyzed}
        return render(request, "analyze.html", params)   
    elif newline=="on":
        analyzed=""
        for ch in djtext:
            if(ch!='\n'):
                analyzed=analyzed+ch
        params={"purpose":"Your Text is","analyzed_text":analyzed}
        return render(request,"analyze.html",params) 
    else:
        return HttpResponse("Error: Please select the checkbox to remove punctuations.")

# def toupper(request):
#     toupper_flag = request.GET.get("touppercase", "off")
#     djtext = request.GET.get("text", "default")

#     if toupper_flag == "on":
#         analyzed = djtext.upper()
#         params = {"purpose": "Made it Uppercase", "analyzed_text": analyzed}
#         return render(request, "analyze.html", params)
#     else:
#         return HttpResponse("Error: Please select the UPPER checkbox.")