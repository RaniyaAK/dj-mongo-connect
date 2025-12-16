# from django.shortcuts import render, redirect
# from .models import Candidates

# def index(request):
#     members = Candidates.objects.all()
#     return render(request, "index.html", {"members": members})

# def add(request):
#     if request.method == "POST":
#         name = request.POST.get("name")
#         age = request.POST.get("age")
#         Candidates.objects.create(name=name, age=age)
#         return redirect("index")
#     return render(request, "add.html")
# views.py


from django.shortcuts import render, redirect
from .models import Candidates


def index(request):
    members = Candidates.objects.all()   # MongoEngine query
    return render(request, "index.html", {"members": members})


def add(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        # MongoDB save
        candidate = Candidates(
            name=name,
            age=int(age)
        )
        candidate.save()
        return redirect("index")
    return render(request, "add.html")



