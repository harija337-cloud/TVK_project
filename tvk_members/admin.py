from django.contrib import admin
from .models import Member
# Register your models here.

@admin.register(Member)
class  MemberAdmin(admin.ModelAdmin):
     list_disply = ('id', 'name', 'phone', 'email', 'district', 'location')
     search_fields = ('name', 'phone')
