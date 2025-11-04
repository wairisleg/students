from django.shortcuts import render, get_object_or_404, redirect
from .models import News
from .forms import NewsForm, RegisterForm 

from django.contrib.auth.models import User 



# список новостей
def news_list(request):
    news = News.objects.all()
    return render(request, "students/index.html", {"news": news})


# детальная страница новости
def news_detail(request, pk):
    item = get_object_or_404(News, pk=pk)
    return render(request, "students/detail.html", {"news": item})


# добавление / редактирование новости
def edit_news(request, pk=None):
    if pk:
        item = get_object_or_404(News, pk=pk)
    else:
        item = None

    if request.method == "POST":
        form = NewsForm(request.POST, request.FILES, instance=item)
        if form.is_valid():
            form.save()
            return redirect("news_list")
    else:
        form = NewsForm(instance=item)

    return render(request, "students/edit_student.html", {"form": form})


# удаление новости
def delete_news(request, pk):
    item = get_object_or_404(News, pk=pk)
    item.delete()
    return redirect("news_list")


def prof_list(request):
    return render(request, "students/prof_list.html", {"user":request.user})



def filter_news(request):
    group = request.GET.get("group")  # берём из query ?group=ИТ-22
    groups = News.objects.values_list("group", flat=True).distinct()
    
    if group:
        news = News.objects.filter(group=group)
    else:
        news = News.objects.all()

    return render(request, "students/filter_news.html", {
        "groups": groups,
        "selected_group": group,
        "news": news,
    })





def register(request): 

    if request.method == "POST": 

        form = RegisterForm(request.POST) 

        if form.is_valid(): 

            user = User.objects.create_user( 

                username=form.cleaned_data["username"], 

                email=form.cleaned_data["email"], 

                password=form.cleaned_data["password"] 

            ) 

            return redirect("login") 

    else: 

        form = RegisterForm() 

    return render(request, "students/register.html", {"form": form}) 