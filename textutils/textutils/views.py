# I have created this file - Rohit Jangra

from django.http import HttpResponse
from pathlib import Path
import markdown
from django.shortcuts import render

def index(request):
    return render(request ,'index.html')
    # return HttpResponse("Rohit Jangra")

def about(Request):
    return HttpResponse("About Rohit Jangra")

def one(Request):
    file_path= Path(__file__).parent / 'one.txt'

    with open(file_path,'r') as file:
        content = file.read()

        html_content = markdown.markdown(content)

    return HttpResponse(html_content)

def index(request):
    return render(request, 'index.html')

def contact(request):
    return render(request, 'contact.html')

def one(request):
    return render(request, 'about.html')

def analyze(request):

    text = request.POST.get('text', '')
    removepunc = request.POST.get('removepunc', 'off')
    capitalize = request.POST.get('capitalize', 'off')
    newlineremover = request.POST.get('newlineremover','off')
    extraspaceremover = request.POST.get('extraspaceremover','off')
    charcount= request.POST.get('charcount','off')

    if not any([removepunc == 'on',
                capitalize == 'on',
                newlineremover == 'on',
                extraspaceremover == 'on',
                charcount == 'on']):

                return HttpResponse("Please select an operation.")

    if removepunc == 'on':

        punctuation = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''

        analyzed = ""

        for char in text:
            if char not in punctuation:
                analyzed = analyzed + char

        text = analyzed


    if capitalize == 'on':

        analyzed = text.upper()

        text = analyzed


    if newlineremover == "on":

        analyzed = ""

        for char in text:
            if char != "\n" and char != "\r":
                analyzed = analyzed + char

        text = analyzed

    if extraspaceremover == "on":

        analyzed = ""
        for index, char in enumerate(text):
                if char != " " or index == 0 or text[index-1] != " ":
                    analyzed += char

        text = analyzed


    if charcount == "on":
        analyzed = ""

        for char in text:
            analyzed = analyzed + char + "\n"

        analyzed = analyzed + "\nTotal Characters: " + str(len(text))

        text = analyzed

    params = {
        'purpose': 'Text Analysis',
        'analyzed_text': text
    }
    return render(request, 'analyze.html', params)
