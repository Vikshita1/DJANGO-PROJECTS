from django.shortcuts import render

# Create your views here.
def myview(request):
    name = "rama"
    animal = "lion"
    bird = "peacock"
    color = "black"
    d = {'Name':name,'Animal': animal,'Bird':bird,'Color':color}
    return render(request,'myapp/1.html',d)