from django.db import models
from django.urls import reverse_lazy
from phonenumber_field.modelfields import PhoneNumberField


class ContactFormModel(models.Model):
    first_name = models.CharField(max_length=50, verbose_name="Ism")
    last_name = models.CharField(max_length=50, verbose_name="Familiya")
    phone_number = PhoneNumberField(help_text="Telefon raqamingizni kiriting (masalan: +998901234567)", verbose_name="Telefon raqam")
    email = models.EmailField(verbose_name="Email manzil")
    message = models.TextField(verbose_name="Yuborilgan xabar")

    def __str__(self):
        return self.first_name + " " + self.last_name

    def get_absolute_url(self):
        return reverse_lazy('home')