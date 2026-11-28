from django.shortcuts import render,redirect
from django.contrib.auth import authenticate,login,logout
from django.contrib import messages
from website.form import SignUpForm
from .models import customer

def home (request):
    member = customer.objects.all()
    #check see if person logging in
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        #Authenticate
        user = authenticate(request, username=username , password=password)
        if user is not None:
            login(request,user)
            messages.success(request,"You have been logged in")
            return redirect('home')
        else:
            messages.error(request,"There was an error loggin in  Please try again")  
    return render(request, 'home.html', {'member':member})



def logout_user(request):
    logout(request)
    messages.success(request,"You Have Been Logged Out")
    return redirect('home')

def register_user(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            # Authenticate and Login
            username = form.cleaned_data['username']
            password1 = form.cleaned_data['password1']
            user = authenticate(username=username,password=password1)
            login(request,user)
            messages.success(request, "You Have Successfully Registered! Welcome")
            return redirect('home')
    else:
        form = SignUpForm()
        return render(request, 'register.html', {'form':form})
    return render(request, 'register.html', {'form':form})

def customer_record(request, pk):
    if request.user.is_authenticated:
        customer_record = customer.objects.get(id = pk)
        return render(request, 'record.html', {'customer_record':customer_record})
    else:
        messages.success(request, "You Must Be Logged in First")
        return redirect('home')

def delete_record(request,pk):
    if request.user.is_authenticated:
        delete_it = customer.objects.get(id = pk)
        delete_it.delete()
        messages.success(request, "Record Has Been Deleted Successfully")
        return redirect('home')
    else:
        messages.success(request, "You Must Be Logged In First")
        return redirect('home')