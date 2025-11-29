from django import forms
from .models import Students, Groups, OTMs

class StudentForm(forms.ModelForm):
    class Meta:
        model = Students
        fields = '__all__'
        widgets = {
            'student_first_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'First Name'}),
            'student_last_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Last Name'}),
            'student_email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'student_phone_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone Number'}),
            'student_birth_year': forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Birth Year'}),
            'student_image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'group_id': forms.Select(attrs={'class': 'form-control'}),
        }


class OTMForm(forms.ModelForm):
    class Meta:
        model = OTMs
        fields = '__all__'
        widgets = {
            'otm_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'University Name'}),
            'otm_email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email'}),
            'otm_phone_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone Number'}),
            'otm_address': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Address'}),
        }


class GroupForm(forms.ModelForm):
    class Meta:
        model = Groups
        fields = '__all__'
        widgets = {
            'group_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Group Name'}),
            'group_field': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Field / Department'}),
            'otm_id': forms.Select(attrs={'class': 'form-control'}),
        }