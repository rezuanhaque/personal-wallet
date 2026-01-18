from django.contrib import admin

# Register your models here.
from .models import *

# Register your models here to make them accessible in the admin interface.
admin.site.register(Transaction)
