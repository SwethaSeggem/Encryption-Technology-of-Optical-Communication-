from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column
from .models import User

class CustomUserCreationForm(UserCreationForm):
    phone = forms.CharField(max_length=15, required=False, label="Phone (Optional)")
    user_type = forms.ChoiceField(choices=User.USER_TYPE_CHOICES, 
                                widget=forms.RadioSelect, label="Account Type")
    
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'phone', 
                 'user_type', 'password1', 'password2']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Row(Column('username'), Column('email')),
            Row(Column('first_name'), Column('last_name')),
            Row(Column('phone'), Column('user_type')),
            Row(Column('password1'), Column('password2')),
            Submit('submit', 'Create Account', css_class='btn-primary btn-lg w-100')
        )
        self.fields['username'].widget.attrs.update({'class': 'form-control'})
        self.fields['email'].widget.attrs.update({'class': 'form-control'})

class CustomAuthenticationForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.layout = Layout(
            Column('username', css_class='mb-3'),
            Column('password', css_class='mb-3'),
            Submit('submit', 'Login', css_class='btn-primary btn-lg w-100')
        )
