from django.shortcuts import render,redirect
from django.views.generic import TemplateView
from django.views.generic import CreateView,UpdateView,DetailView
from django.views import View
from app1.forms import CreateAccountForm,UpdateAccountForm,TransactionForm
from django.urls import reverse_lazy
from app1.models import Account,Transaction
# Create your views here.
class HomeTemplate(TemplateView):
    template_name= 'base.html'
class CreateAccountView(CreateView):
    form_class=CreateAccountForm
    template_name= 'create_acc.html'
    success_url=reverse_lazy('home')
class UpdateAccountView(UpdateView):
    model=Account
    form_class=UpdateAccountForm
    template_name= 'update_acc.html'
    success_url=reverse_lazy('home')
class EditAccountView(TemplateView):
    template_name='update_input.html'
class ReadAccountView(View):
    def get(self,request):
        accno=request.GET.get('accno')
        url= '/update_acc/'+str(accno)
        response=redirect(url)
        return response
class AccountDetailsView(DetailView):
    model=Account
    template_name= 'details.html'
    context_object_name= 'acc'
class ReadAccountView1(View):
    def get(self,request):
        accno=request.GET.get('accno')
        url='/details_acc/'+str(accno)
        response=redirect(url)
        return response
class ReadAccountTemplate(TemplateView):
    template_name= 'details_input.html'
class TransactionTemplateView(TemplateView):
    template_name= 'transaction.html'
    def get_context_data(self, **kwargs):
        context=super().get_context_data()
        context['form']=TransactionForm()
        return context
class TransactionView(View):
    def post(self,request):
        accno=request.POST.get('accno')
        ttype=request.POST.get('ttype')
        tamt=request.POST.get('tamt')
        tdate=request.POST.get('tdate')
        account=Account.objects.get(accno=accno)
        if ttype=="Deposit":
            account.balance=account.balance+int(tamt)
        elif ttype== "Withdraw":
            account.balance=account.balance-int(tamt)
            account.save()
            t1=Transaction(accno=account,tamt=tamt,tdate=tdate,ttype=ttype)
            t1.save()
            response=redirect(reverse_lazy('home'))
            return response
class TransactionsHistTemp(TemplateView):
    template_name= "trans_temp.html"
class TransactionHistView(View):
    def get(self,request):
        accno=request.GET.get('accno')
        account=Account.objects.get(accno=accno)
        qs=Transaction.objects.filter(accno=account)
        response=render(request,'trans_repo.html',context={'qs':qs})
        return response