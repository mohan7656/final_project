from django.shortcuts import render,redirect
from django.http import HttpResponse
from base.models import  Category,Articles
from django.contrib.auth.models import User
from base.forms import RegistrationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import auth,messages
from django.contrib.auth.decorators import login_required
# from django.core.mail import send_mail
# from django.utils.http import urlsafe_base64_decode
# from django.utils.encoding import force_bytes
# from django.contrib.auth.tokens import default_token_generator


# Create your views here.
def home(request):
    context ={
        'articles':Articles.objects.filter(status='published',is_treanding='True').order_by('-updated_at'),
        'non_treanding':Articles.objects.filter(status='published',is_treanding='False')
    }
    return render(request,'home.html',context)


def category_articles(request,cat):
    category=Category.objects.get(category_name=cat)

    context={
        'articles':Articles.objects.filter(category=category.id),
        'categorie':category
    }
    return render(request,'category.html',context)

@login_required(login_url='login')
def single_article(request,slug):
    data={
        'singleArticle':Articles.objects.get(slug=slug)
    }
    return render(request,'singleArticle.html',data)

def Register(request):
    if request.method=='POST':
        form=RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
        else:
            return render(request,'register.html',{'form':form})
    form={
    'form':RegistrationForm()
    }
    return render(request,'register.html',form)


def Login(request):
    if request.method=='POST':
        form=AuthenticationForm(request,request.POST)
        if form.is_valid():
            username=form.cleaned_data['username']
            password=form.cleaned_data['password']
            user=auth.authenticate(username=username,password=password)
            if user is not None:
                auth.login(request,user)
                return redirect('home')
        else:
            return render(request,'login.html',{'form':form})
    form= AuthenticationForm()
    return render(request,'login.html',{'form':form})

def logout(request):
    auth.logout(request)
    return redirect('home')

# def passwordReset(request):