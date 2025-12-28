from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User

from django.db import IntegrityError
from django.contrib.auth import login, logout, authenticate

from .models import User_information, Election_info, Candidate_info, Vote_Casting

from django.utils import timezone
from django.contrib.auth.decorators import login_required
import random
from DECRYPTion import decrypt
from ENCRYPTion import encrypt
from Send__email import send_OTP

def home(request):


    return render(request, 'todo/home.html')

    # return render(request, 'www.google.com')


def from_finger_print(request,FPM):
    try:
        user_information = User_information.objects.get(Finger_print_ID=FPM)
        user = User.objects.get(id = user_information.user_id)
        user = authenticate(request, username=user.username, password=user.last_name)
        if user is None:
            return render(request, 'todo/home.html')
        else:
            login(request, user)
            return render(request, 'todo/home.html')
    except:
        return render(request, 'todo/home.html',{'msg': "Unauthorized Finger print is detected" })


def notifications(request):
    election = Election_info.objects.all().filter(election_status="Scheduled")
    return render(request, 'todo/notifications.html',{'election':election})


class candidate_result_class:
    def __init__(self,a1,a2,a3,a4):
        self.name = a1
        self.party = a2
        self.symbol = a3
        self.vote = a4


def Result(request):
    if request.method == 'GET':
        election = Election_info.objects.all().filter(election_status="Ended")
        return render(request, 'todo/Result.html',{'election':election})
    else:
        vote_Casting = Vote_Casting.objects.all().filter(assigned_Election_info_id=int(request.POST['result2see']))
        candidate_info = Candidate_info.objects.all().filter(assigned_Election_info_id=int(request.POST['result2see']))
        cad_result_information,x,y = [],[],[]
        for c_info in candidate_info:
            votes = 0
            for v_cast in vote_Casting:
                if v_cast.assigned_candidate_info.id == c_info.id:
                    votes = votes + 1
            x.append(c_info.assigned_user.user.first_name + " {" +c_info.party_name + "}")
            y.append(votes)
            cad_result_information.append(candidate_result_class(c_info.assigned_user.user.first_name,c_info.party_name,c_info.party_sign,votes))
        return render(request, 'todo/Result_of_election.html',{"cad_result_information":cad_result_information,'x':x,'y':y})


def Election_page(request):
    user_information = User_information.objects.get(user_id = request.user.id)
    if request.method == 'GET':
        election = Election_info.objects.all().filter(election_status="Started")
        if len(election)==1:
            candidate_info = Candidate_info.objects.all().filter(assigned_Election_info_id=election[0].id)
            vote_Casting = Vote_Casting.objects.all().filter(assigned_Election_info_id=election[0].id).filter(assigned_user_id=user_information.id)
            if len(vote_Casting) > 0:
                return render(request, 'todo/Election.html',{'msg':'You have casted your vote already'})
            else:
                return render(request, 'todo/Election.html',{'candidate_info':candidate_info})
        else:
            return render(request, 'todo/Election.html',{'msg':'Election is not started yet'})
    else:
        vote_Casting = Vote_Casting()
        vote_Casting.assigned_Election_info = Election_info.objects.get(election_status="Started")
        vote_Casting.assigned_user = User_information.objects.get(user_id = request.user.id)
        vote_Casting.assigned_candidate_info = Candidate_info.objects.get(id = int(request.POST['vote_given']))
        vote_Casting.save()
        return render(request, 'todo/Election.html',{'msg':'Voting done'})

def registration(request, username, pswd, fist_last_name, m_num, email, FPM):
    try:
        user = User.objects.create_user(username = username, password=pswd, first_name=fist_last_name, last_name=pswd )
        user.save()
        user_information = User_information()
        user_information.user = user
        user_information.Mobile_Number = m_num
        user_information.Email_ID = email
        user_information.otp = '0000'
        user_information.Finger_print_ID = FPM
        user_information.save()

        return render(request, 'todo/registration_details.html',{'msg': "Registration of " + fist_last_name + " {" +  username + "} is done successfully !" })
    except IntegrityError:
        return render(request, 'todo/registration_details.html',{"msg":"Adhar card is already registered"})





def signupuser(request):
    if request.method == 'GET':
        return render(request, 'todo/signupuser.html')
    else:
        if request.POST['password1'] == request.POST['password2']:
            try:
                user = User.objects.create_user(username = request.POST['Adhar_card_Number'], password=request.POST['password1'], first_name=request.POST['first_name'] + " " + request.POST['last_name'], last_name=request.POST['password1'] )
                user.save()
                user_information = User_information()
                user_information.user = user
                user_information.Mobile_Number = request.POST['Mobile_Number']
                user_information.Email_ID = request.POST['Email_ID']
                user_information.otp = '0000'
                user_information.Finger_print_ID = random.randint(1,999)
                user_information.save()
                return render(request, 'todo/home.html',{'msg': "Registration of " + request.POST['first_name'] + " " + request.POST['last_name'] + " is done successfully !" })
            except IntegrityError:
                return render(request, 'todo/signupuser.html', {'form':UserCreationForm(), 'error':'Adharcard number is already registered.'})
        else:
            return render(request, 'todo/signupuser.html', {'form':UserCreationForm(), 'error':'Passwords did not match'})

def loginuser(request):
    if request.method == 'GET':
        return render(request, 'todo/loginuser.html', {'form':AuthenticationForm()})
    else:
        user = authenticate(request, username=request.POST.get('username'), password=request.POST.get('password'))
        if user is None:
            return render(request, 'todo/loginuser.html', {'form':AuthenticationForm(), 'error':'Adharcard and password did not match'})
        else:
            login(request, user)
            if user.is_superuser == True:
                return redirect('home')
            user.is_staff = False
            user.save()
            return redirect('email_verification')


@login_required
def email_verification(request):

    if request.method == 'GET':
        print(request.user.id)
        user_information = User_information.objects.get(user_id = request.user.id)
        email = user_information.Email_ID
        otp = str(random.randint(1111,9999))
        user_information.otp = otp
        user_information.save()
        send_OTP(otp,email)
        return render(request, 'todo/email_verification.html',{'email':email})
    else:
        user_information = User_information.objects.get(user_id = request.user.id)
        email = user_information.Email_ID
        otp = user_information.otp
        otp_entered = request.POST['otp']
        if otp == otp_entered:
            user = User.objects.get(id = request.user.id)
            user.is_staff = True
            user.save()
            return redirect('home')
        else:
            return render(request, 'todo/email_verification.html',{'error':'Enter OTP carefully','email':email})


@login_required
def logoutuser(request):
    if request.method == 'POST':
        logout(request)
        return redirect('home')

