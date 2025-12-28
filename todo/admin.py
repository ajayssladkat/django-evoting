from django.contrib import admin
from .models import User_information, Election_info, Candidate_info, Vote_Casting


@admin.register(User_information, Election_info, Candidate_info, Vote_Casting)
class PersonAdmin(admin.ModelAdmin):
    pass