from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Layout, Submit, Row, Column, Div
from .models import EncryptionKey

class KeyGenerationForm(forms.Form):
    key_type = forms.ChoiceField(
        choices=EncryptionKey.KEY_TYPE_CHOICES,
        widget=forms.RadioSelect(attrs={'class': 'form-check-input'}),
        label="Select Key Algorithm"
    )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            Div(
                Row(Column('key_type', css_class='form-check form-switch'), css_class='mb-4'),
                css_class='row justify-content-center'
            ),
            Submit('generate', '🚀 Generate AI Key', css_class='btn btn-primary btn-lg w-100 shadow-lg')
        )

class EncryptDataForm(forms.Form):
    input_data = forms.CharField(
        widget=forms.Textarea(attrs={
            'rows': 5, 
            'placeholder': 'Enter sensitive data for chaotic encryption...',
            'class': 'form-control'
        }),
        label="Data to Encrypt"
    )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.layout = Layout(
            'input_data',
            Submit('encrypt', '🔒 Encrypt Now', css_class='btn btn-success btn-lg w-100 shadow-lg mt-3')
        )

class DecryptDataForm(forms.Form):
    encrypted_data = forms.CharField(
        widget=forms.Textarea(attrs={
            'rows': 5, 
            'placeholder': 'Paste encrypted data (Base64 format)...',
            'class': 'form-control form-control-lg'
        }),
        label="Encrypted Data"
    )
    
    key = forms.ModelChoiceField(
        queryset=EncryptionKey.objects.all(),
        empty_label="-- Select Key for Decryption --",
        widget=forms.Select(attrs={'class': 'form-select form-select-lg'}),
        label="Select Decryption Key"
    )
    
    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if user:
            self.fields['key'].queryset = EncryptionKey.objects.filter(user=user, is_active=True).order_by('-created_at')
