from django.shortcuts import render, redirect
from . models import UserRegisterTable
from django.conf import settings
from django.contrib import messages
# ---------------------------------------------------------------------------------
def AdminBasePage(request):
    return render(request,'base/main.html')
#-----------------------------------------------------------------------------------

def UserLoginPage(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        try:
            user = UserRegisterTable.objects.get(username=username, password=password)
            if user.is_active:
               request.session['username'] = user.username
               request.session['email'] = user.email
               request.session['address'] = user.address
               user = request.session['username']
               return render(request, 'users/userbase.html',{'user':user})
            else:
                messages.error(request, 'Your Account is not Activated, Please Activate and Try again.')
        except UserRegisterTable.DoesNotExist:
            messages.error(request, 'Invalid username or password.') 

    return render(request, 'admins/userlogin.html')
#------------------------------------------------------------------------------------

def AdminLoginPage(request):
    if request.method == 'POST':
       usrid = request.POST.get('username')
       pswd = request.POST.get('password')
       print("User ID is = ", usrid)
       if usrid == 'admin' and pswd == 'admin':
           return render(request, 'admins/adminbase.html')
       else:
           messages.success(request, 'Please Check Your Login Details')
    return render(request, 'admins/adminlogin.html')

#------------------------------------------------------------------------------------
def UserRegisterPage(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        phone = request.POST['phone']
        password = request.POST['password']
        address = request.POST['address']

        if UserRegisterTable.objects.filter(username=username).exists():
            return render(request, 'admins/register.html', {'error': 'Username already exists'})
        if UserRegisterTable.objects.filter(email=email).exists():
            return render(request, 'admins/register.html', {'error': 'Email already exists'})
        user = UserRegisterTable.objects.create(
            username=username,
            email=email,
            phone=phone,
            password=password,
            address=address,
        )
        user.save()
        print('data saved ...........................')
        return render(request, 'admins/register.html')

    return render(request, 'admins/register.html')

#----------------------------------------------------------------------------------------------------------------

def UsersViewPage(request):
    users = UserRegisterTable.objects.all()
    return render(request, 'admins/userlist.html', {'users':users})

#----------------------------------------------------------------------------------------------------------------

def ActivateUser(request):
    if request.method == 'GET' and 'id' in request.GET:
        uid = request.GET.get('id')
        print(uid)  # Optional: Print for debugging purposes
        try:
            UserRegisterTable.objects.filter(id=uid).update(is_active=True)
            users = UserRegisterTable.objects.all()
        except Exception as e:
            print(e)    
    return render(request, 'admins/userlist.html', {'users': users})
#----------------------------------------------------------------------------------------------------------------
def DeactivateUser(request):
    if request.method == 'GET' and 'id' in request.GET:
        uid = request.GET.get('id')
        print(uid)  # Optional: Print for debugging purposes
        try:
            UserRegisterTable.objects.filter(id=uid).update(is_active=False)
            users = UserRegisterTable.objects.all()
        except Exception as e:
            print(e)    
    return render(request, 'admins/userlist.html', {'users': users})

#--------------------------------------------------------------------------------------------------------------------

def adminhome(request):
    return render(request, 'admins/adminbase.html')

#------------------------------------------------------------------------------------------------------------

def home(request):
    return render(request, 'base/main.html')