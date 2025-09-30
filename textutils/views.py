#I have created this file
from ssl import Purpose
from django.http import HttpResponse
from django.shortcuts import render
from .models import ContactMessage

"""code for :personal navigator 
def index(request):
   return HttpResponse('''<h1>Hello Vaibhav</h1> 
    <a href="https://www.youtube.com/results?search_query=django+code+with+harry">
    Django Code with Harry</a><br>
    <a href="https://www.facebook.com">Facebook</a><br>
    <a href="https://www.flipkart.com">Flipkart</a><br>
    <a href="https://news.google.com">News</a><br>
    <a href="https://www.google.com">Google</a><br>''')
    
def about(request):
    return HttpResponse("About Vaibhav")

code for :pipeline
def index(request):
    return HttpResponse('''<h2>Home</h2> 
    <a href="/removepunctuation">Remove Punctuation</a><br>
     <a href="/capfirst">Capitalize First</a><br>
    <a href="/newlineremove">Remove Newline</a><br>
    <a href="/spaceremove">Remove Space</a><br>
    <a href="/charcount">Character Count</a>
    ''')

def removepunctuation(request):
    return HttpResponse('''<h2> removepunctuation <h2>  <a href="/">Back</a>''')

def capfirst(request):
    return HttpResponse('''<h2> capatalize first <h2> <a href="/">Back</a>''')

def newlineremove(request):
    return HttpResponse('''<h2> Remove newline <h2>  <a href="/">Back</a>''')

def spaceremove(request):
    return HttpResponse('''<h2> Remove space <h2>  <a href="/">Back</a>''')

def charcount(request):
  return HttpResponse('''<h2> character count <h2>  <a href="/">Back</a>''')

 
code for:templates
 def index(request):
  return render (request,'textutils/index.html')
 
def removepunctuation(request):
   Get.get returns text in input tag & textarea otherwise return default value
   djtext=request.GET.get('text','default')#for video 9:textutils homepage
   print(djtext)#analyze text
   return HttpResponse('''<h2> remove punctuation <h2>  ''')

def capfirst(request):
   return HttpResponse('''<h2> capatalize first <h2>''')

def newlineremove(request):
  return HttpResponse('''<h2> Remove newline <h2>  ''')

def spaceremove(request):
    return HttpResponse('''<h2> Removeproceed space <h2>  ''')

def charcount(request):
  returnHttpResponse('''<h2> character count <h2>  ''')
"""
 #code for :Backend , remove punctuation

def index(request):
  return render (request,'textutils/index.html')
 
def analyze(request):
   #Get.get returns text in input tag & textarea otherwise return default value
   djtext=request.POST.get('text','default')#for video 9:textutils homepage
   print(djtext)
   #check checkbox values
   removepunctuation=request.POST.get('removepunctuation','off')
   Fullcaps=request.POST.get('Fullcaps','off')#for adding feature to textutils
   Newlineremover=request.POST.get('Newlineremover','off')
   extraspaceremover=request.POST.get('extraspaceremover','off')
   punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
   analyzed=""
   purposes=[]
   analyzed = djtext  # Initialize analyzed with the input text
   
   #code for :adding features and performing only one task in textutils site
   """if removepunctuation == "on": #check which checkbox is on
      for char in djtext:
         if char not in punctuations:
            analyzed = analyzed + char
      params = {'purpose': 'Remove punctuations', 'analyzed_text': analyzed}
      return render(request, 'textutils/analyze.html', params)
   
   elif Fullcaps == "on":
      analyzed = ""
      for char in djtext:
         analyzed = analyzed + char.upper()
      params = {'purpose': 'Change To Uppercase', 'analyzed_text': analyzed}
      return render(request, 'textutils/analyze.html', params)

   elif extraspaceremover == "on":
      analyzed = ""
      for index, char in enumerate(djtext):
         if not (djtext[index] == " " and index + 1 < len(djtext) and djtext[index + 1] == " "):
            analyzed = analyzed + char
      params = {'purpose': 'Space is Removed', 'analyzed_text': analyzed}
      return render(request, 'textutils/analyze.html', params)

   elif Newlineremover == "on":
      analyzed = ""
      for char in djtext:
         if char != "\n":
            analyzed = analyzed + char
      params = {'purpose': 'Removed new line', 'analyzed_text': analyzed}
      return render(request, 'textutils/analyze.html', params)

   else:
      return HttpResponse("Error")
  
 """
    
#code for:Bootstrap
# Code for : Revamping means performing multiple task in textutils website
   if removepunctuation == "on":
        temp = ""
        for char in analyzed:
            if char not in punctuations:
                temp += char
        analyzed = temp
        purposes.append("Removed Punctuations")

   if Fullcaps == "on":
        temp = ""
        for char in analyzed:
            temp += char.upper()
        analyzed = temp
        purposes.append("Changed to Uppercase")

   if extraspaceremover == "on":
        temp = ""
        for index, char in enumerate(analyzed):
            if not (char == " " and index + 1 < len(analyzed) and analyzed[index + 1] == " "):
                temp += char
        analyzed = temp
        purposes.append("Removed Extra Spaces")

   if Newlineremover == "on":
        temp = ""
        for char in analyzed:
            if char != "\n" and char != "\r":
                temp += char
        analyzed = temp
        purposes.append("Removed New Lines")

    # If no option selected
   if not purposes:
        return HttpResponse("Error: Please select at least one option")

   params = {'purposes': ", ".join(purposes), 'analyzed_text': analyzed}
   return render(request, 'textutils/analyze.html', params)

def index2(request):
    return render(request, 'textutils/index2.html')

def about(request):
    return render(request, 'textutils/about.html')

def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        ContactMessage.objects.create(name=name, email=email, message=message)

        return render(request, 'contact.html', {
            "title": "Contact Us",
            "success": True
        })

    return render(request, 'contact.html', {"title": "Contact Us"})
