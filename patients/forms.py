from django import forms
from .models import Patient
from datetime import date

class PatientForm(forms.ModelForm):

    class Meta:
        model = Patient
        fields = '__all__'

    def clean_date_of_birth(self):
        dob = self.cleaned_data['date_of_birth']

        if dob > date.today():
            raise forms.ValidationError(
                "Date of birth cannot be future date"
            )

        return dob