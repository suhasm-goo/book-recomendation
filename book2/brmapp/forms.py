from django import forms
from django.contrib.auth.models import User
from .models import Book, LibrarianProfile


class BookForm(forms.ModelForm):
    """Form for creating and editing books, with validation."""

    class Meta:
        model = Book
        fields = ['book_id', 'title', 'price', 'rating', 'stock', 'cover']
        widgets = {
            'book_id': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. BK-001'}),
            'title':   forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Enter book title'}),
            'price':   forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '0.00', 'step': '0.01', 'min': '0'}),
            'rating':  forms.Select(attrs={'class': 'form-input'}),
            'stock':   forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '0', 'min': '0'}),
            'cover':   forms.FileInput(attrs={'class': 'form-file', 'accept': 'image/*'}),
        }
        labels = {
            'book_id': 'Book ID',
            'cover': 'Cover Image (optional)',
        }

    def clean_book_id(self):
        book_id = self.cleaned_data.get('book_id', '').strip()
        if book_id:
            qs = Book.objects.filter(book_id=book_id)
            if self.instance.pk:
                qs = qs.exclude(pk=self.instance.pk)
            if qs.exists():
                raise forms.ValidationError(f'Book ID "{book_id}" is already used. Choose a unique ID.')
        return book_id or None

    def clean_title(self):
        title = self.cleaned_data.get('title', '').strip()
        if not title:
            raise forms.ValidationError('Title is required.')
        return title

    def clean_price(self):
        price = self.cleaned_data.get('price')
        if price is not None and price < 0:
            raise forms.ValidationError('Price cannot be negative.')
        return price

    def clean_stock(self):
        stock = self.cleaned_data.get('stock')
        if stock is not None and stock < 0:
            raise forms.ValidationError('Stock cannot be negative.')
        return stock


class ProfileForm(forms.Form):
    """Form for updating user profile details and password."""

    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Username'})
    )
    email = forms.EmailField(
        required=False,
        widget=forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'Email address'})
    )
    full_name = forms.CharField(
        max_length=150, required=False,
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Your full name'})
    )
    phone_number = forms.CharField(
        max_length=20, required=False,
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': '+91-9876543210'})
    )
    department = forms.CharField(
        max_length=100, required=False,
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'e.g. Library Services'})
    )
    new_password = forms.CharField(
        required=False,
        widget=forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'New password (min. 8 chars)'}),
        help_text='Leave blank to keep your current password.'
    )
    confirm_password = forms.CharField(
        required=False,
        widget=forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'Confirm new password'})
    )

    def clean_username(self):
        username = self.cleaned_data.get('username', '').strip()
        if not username:
            raise forms.ValidationError('Username cannot be empty.')
        if len(username) < 3:
            raise forms.ValidationError('Username must be at least 3 characters.')
        return username

    def clean(self):
        cleaned = super().clean()
        pw  = cleaned.get('new_password', '')
        cpw = cleaned.get('confirm_password', '')
        if pw and len(pw) < 8:
            self.add_error('new_password', 'Password must be at least 8 characters.')
        if pw and pw != cpw:
            self.add_error('confirm_password', 'Passwords do not match.')
        return cleaned


class SignupForm(forms.Form):
    """Form for new user registration with validation."""

    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Choose a username'})
    )
    email = forms.EmailField(
        required=False,
        widget=forms.EmailInput(attrs={'class': 'form-input', 'placeholder': 'your@email.com (optional)'})
    )
    password1 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'Min. 8 characters'}),
        label='Password'
    )
    password2 = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-input', 'placeholder': 'Repeat your password'}),
        label='Confirm Password'
    )

    def clean_username(self):
        username = self.cleaned_data.get('username', '').strip()
        if not username:
            raise forms.ValidationError('Username is required.')
        if len(username) < 3:
            raise forms.ValidationError('Username must be at least 3 characters.')
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('This username is already taken.')
        return username

    def clean_password1(self):
        pw = self.cleaned_data.get('password1', '')
        if len(pw) < 8:
            raise forms.ValidationError('Password must be at least 8 characters.')
        if pw.isdigit():
            raise forms.ValidationError('Password cannot be entirely numeric.')
        return pw

    def clean(self):
        cleaned = super().clean()
        pw1 = cleaned.get('password1', '')
        pw2 = cleaned.get('password2', '')
        if pw1 and pw2 and pw1 != pw2:
            self.add_error('password2', 'Passwords do not match.')
        return cleaned
