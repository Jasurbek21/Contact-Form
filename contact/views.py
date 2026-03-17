from django.urls import reverse_lazy
from django.views.generic.edit import CreateView
from django.views.generic.list import ListView


from django.shortcuts import render
from django.views.generic import CreateView

from .models import ContactFormModel


# Create your views here.

class ContactCreateView(CreateView):
    model = ContactFormModel
    template_name = 'home.html'
    fields = ['first_name', 'last_name', 'phone_number', 'email', 'message']
    success_url = reverse_lazy('xabarlar')

class ContactListView(ListView):
    model = ContactFormModel
    template_name = 'contact_list.html'
    context_object_name = 'contacts'
