from django import forms


class ArithmeticForm(forms.Form):
    num1=forms.IntegerField(widget=forms.NumberInput(attrs={"class":"form-control text-primary"}))
    num2=forms.IntegerField(widget=forms.NumberInput(attrs={"class":"form-control  mb-3 "}))