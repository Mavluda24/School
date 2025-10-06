from django.urls import path
from .views import index,login,clas,fan,test,test_view,test_natija,student

urlpatterns = [
    path('', index, name='index'),
    path('login/',login, name='login'),
    path('clas/',clas, name='clas'),
    path('fan/',fan, name='fan'),
    path('tests/',test,name='tests'),
    path('quiz/', test_view, name='quiz'),
    path('natija/',test_natija, name='test_natija'),
    path('student/',student,name='student'),
]