from django import forms
import re


class SurveyForm(forms.Form):
    name = forms.CharField(
        label='Имя',
        max_length=100,
        widget=forms.TextInput(attrs={
            'placeholder': 'Введите ваше имя',
            'class': 'glass-input'
        })
    )
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={
            'placeholder': 'example@mail.com',
            'class': 'glass-input'
        })
    )
    age = forms.IntegerField(
        label='Возраст',
        min_value=1,
        max_value=120,
        widget=forms.NumberInput(attrs={
            'placeholder': 'Введите ваш возраст',
            'class': 'glass-input'
        })
    )

    def clean_name(self):
        name = self.cleaned_data.get('name')
        if not name:
            raise forms.ValidationError('Имя обязательно для заполнения.')
        if len(name.strip()) < 2:
            raise forms.ValidationError('Имя должно содержать минимум 2 символа.')
        if not re.match(r'^[a-zA-Zа-яА-ЯёЁ\s\-]+$', name):
            raise forms.ValidationError('Имя может содержать только буквы, пробелы и дефисы.')
        return name.strip()

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not email:
            raise forms.ValidationError('Email обязателен для заполнения.')
        # Дополнительная проверка формата email на сервере
        email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_regex, email):
            raise forms.ValidationError('Введите корректный адрес электронной почты.')
        return email.lower().strip()

    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age is None:
            raise forms.ValidationError('Возраст обязателен для заполнения.')
        try:
            age = int(age)
        except (ValueError, TypeError):
            raise forms.ValidationError('Возраст должен быть числом.')
        if age < 1:
            raise forms.ValidationError('Возраст должен быть не менее 1 года.')
        if age > 120:
            raise forms.ValidationError('Возраст не может превышать 120 лет.')
        return age

