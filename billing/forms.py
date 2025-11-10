from django import forms

class BillingForm(forms.Form):
    customer_email = forms.EmailField()
    paid_amount = forms.FloatField()
