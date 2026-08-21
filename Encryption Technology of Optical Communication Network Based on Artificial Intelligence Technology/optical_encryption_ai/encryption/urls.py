from django.urls import path
from . import views

app_name = 'encryption'

urlpatterns = [
    path('generate/', views.generate_key, name='generate_key'),
    path('keys/', views.key_list, name='key_list'),
    path('keys/<uuid:key_id>/', views.key_detail, name='key_detail'),
    path('encrypt/', views.encrypt_data, name='encrypt_data'),
    path('decrypt/', views.decrypt_data, name='decrypt_data'),
]
