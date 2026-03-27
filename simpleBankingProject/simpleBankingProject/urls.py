"""
URL configuration for simpleBankingProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app1.views import *
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', HomeTemplate.as_view(), name="Home"),
    path('create_acc/',CreateAccountView.as_view()),
    path('update_acc/<int:pk>/',UpdateAccountView.as_view()),
    path('edit_acc/',EditAccountView.as_view()),
    path('read_accno/',ReadAccountView.as_view()),
    path('read_accno1/',ReadAccountView1.as_view()),
    path('details_acc/<int:pk>/', AccountDetailsView.as_view()),
    path('read_account/',ReadAccountTemplate.as_view()),
    path('trans_temp/',TransactionTemplateView.as_view()),
    path('trans/',TransactionView.as_view()),
    path('transhist_temp/',TransactionsHistTemp.as_view()),
    path('transhist/',TransactionHistView.as_view()),
]
