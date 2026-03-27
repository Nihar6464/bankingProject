from django import forms
from app1.models import Account,Transaction
class CreateAccountForm(forms.ModelForm):
    class Meta:
        model=Account
        fields= "__all__"
class UpdateAccountForm(forms.ModelForm):
    class Meta:
        model=Account
        fields=['email']
class TransactionForm(forms.Form):
    d1={'Deposit':'Deposit','Withdraw':'Withdraw'}
    accno=forms.IntegerField()
    ttype=forms.ChoiceField(choices=d1)
    tamt=forms.FloatField()
    tdate=forms.DateField()