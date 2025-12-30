from django.shortcuts import render,HttpResponse,redirect
from appfinal.models import category,Articles
from appfinal.forms import RegistrationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import auth
from django.contrib.auth.decorators import login_required

def home(req):
    # return HttpResponse('This is home page.....')
    context={
        # 'categories':category.objects.all(),
        'article':Articles.objects.filter(Status='published',is_trending=True),
        'not_trending_Articles':Articles.objects.filter(Status='published',is_trending=False).order_by('-Updated_at')
    }
    return render(req,'home.html',context)

def category_Articles(req,cat):
    # return HttpResponse(f"This is category page for {cat}") 
    key=category.objects.get(category_name=cat)
    context={
        'cat':cat,
        'Articles':Articles.objects.filter(Category=key.id)
    }   
    
    return render(req,'category.html',context)

@login_required(login_url='login page')
def Single_Articles(req,info):
    detail={
        'article':Articles.objects.get(slug=info)
    }
    return render(req,'Singlearticle.html',detail)

def Register(req):
    if req.method=='POST':
        form=RegistrationForm(req.POST)
        if form.is_valid():
            form.save()
            return redirect('login page')
        else:
            return render(req,'register.html',{'form':form})
    form=RegistrationForm()
    return render(req,'register.html',{'form':form})

def Login(req):
    if req.method=='POST':
        form=AuthenticationForm(req,req.POST)
        if form.is_valid():
            username=form.cleaned_data['username']
            password=form.cleaned_data['password']
            user=auth.authenticate(username=username,password=password)
            if user is not None:
                auth.login(req,user)
                return redirect('home')
        else:
            return render(req,'Login.html',{'form':form})
        
    form=AuthenticationForm()
    return render(req,'Login.html',{'form':form})

def Logout(req):

    auth.logout(req)
    return redirect('home')