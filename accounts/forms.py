from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True, label='Email адрес')

    class Meta(UserCreationForm.Meta):
        model = User
        fields = ('username', 'email')
        labels = {
            'username': 'Имя пользователя (Логин)',
        }
        help_texts = {
            'username': 'Обязательное поле. Не более 150 символов. Только буквы, цифры и @/./+/-/_.',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Переводим подсказки для паролей на русский и делаем их короче
        self.fields['password1'].label = 'Пароль'
        self.fields['password1'].help_text = 'Пароль должен содержать минимум 8 символов и не быть слишком простым (например, не только цифры).'
        self.fields['password2'].label = 'Подтверждение пароля'
        self.fields['password2'].help_text = 'Введите тот же пароль, что и выше, для проверки.'