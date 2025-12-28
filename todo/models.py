from django.db import models
from django.contrib.auth.models import User
from DECRYPTion import decrypt
from ENCRYPTion import encrypt


class User_information(models.Model):
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name='user_information')    
    Mobile_Number = models.CharField(max_length=40)
    Email_ID = models.CharField(max_length=40)
    otp = models.CharField(max_length=40)
    Finger_print_ID = models.CharField(max_length=40)
    def __str__(self):
        return self.user.first_name + " {" + self.user.username + "}"


class Election_info(models.Model):
    status_choices = (('Scheduled', 'Scheduled'), ('Started', 'Started'),('Ended', 'Ended'))
    election_name = models.CharField(max_length=40)
    election_date = models.DateField(null=True,blank=True)
    election_status = models.CharField(max_length=40, choices=status_choices)
    def __str__(self):
        return self.election_name + " {" + self.election_status + "}"
	

class Candidate_info(models.Model):
    assigned_Election_info=models.ForeignKey(Election_info,on_delete=models.CASCADE,related_name='candidate_info')
    assigned_user=models.ForeignKey(User_information,on_delete=models.CASCADE,related_name='candidate_info')
    party_name = models.CharField(max_length=40)
    party_sign= models.ImageField(upload_to='static/party_signs/',null=True,blank=True)
    def __str__(self):
        return self.assigned_Election_info.election_name + " {" + self.assigned_user.user.first_name + "}"

	
class Vote_Casting(models.Model):
    assigned_Election_info=models.ForeignKey(Election_info,on_delete=models.CASCADE,related_name='vote_casting') 
    assigned_user=models.ForeignKey(User_information,on_delete=models.CASCADE,related_name='vote_casting')              # the one who is casting vote
    assigned_candidate_info=models.ForeignKey(Candidate_info,on_delete=models.CASCADE,related_name='vote_casting')      # candidate to the vote is givem



