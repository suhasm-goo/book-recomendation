from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.models import User
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q, Avg, Sum
from .models import Book, LibrarianProfile
from .forms import BookForm, ProfileForm, SignupForm


# ══════════════════════════════════════════════════════════════════════════════
# Authentication
# ══════════════════════════════════════════════════════════════════════════════

def login_view(request):
    """Handle user login — GET shows the form, POST authenticates."""
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')

        if not username or not password:
            messages.error(request, 'Please enter both username and password.')
        else:
            user = authenticate(request, username=username, password=password)
            if user:
                login(request, user)
                messages.success(request, f'Welcome back, {user.username}!')
                return redirect('home')
            else:
                messages.error(request, 'Invalid username or password. Please try again.')

    return render(request, 'login.html')


def signup_view(request):
    """Handle new user registration."""
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            user = User.objects.create_user(
                username=data['username'],
                email=data.get('email', ''),
                password=data['password1'],
            )
            # Create a LibrarianProfile for the new user
            LibrarianProfile.objects.get_or_create(user=user)

            messages.success(request, f'Account created successfully! Please sign in.')
            return redirect('login')
    else:
        form = SignupForm()

    return render(request, 'signup.html', {'form': form})


def logout_view(request):
    """Log the user out and redirect to login."""
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')


# ══════════════════════════════════════════════════════════════════════════════
# Home / Dashboard
# ══════════════════════════════════════════════════════════════════════════════

@login_required
def home_view(request):
    """Dashboard showing stats and recent books."""
    books = Book.objects.all().order_by('-id')

    # Search (optional)
    q = request.GET.get('q', '').strip()
    if q:
        books = books.filter(Q(title__icontains=q) | Q(book_id__icontains=q))

    # Aggregate statistics
    all_books = Book.objects.all()
    stats = {
        'total_books':  all_books.count(),
        'total_stock':  all_books.aggregate(s=Sum('stock'))['s'] or 0,
        'avg_rating':   round(all_books.aggregate(a=Avg('rating'))['a'] or 0, 1),
        'out_of_stock': all_books.filter(stock=0).count(),
    }

    return render(request, 'home.html', {
        'books': books[:8],   # Show only the latest 8 on home
        'stats': stats,
        'q': q,
    })


# ══════════════════════════════════════════════════════════════════════════════
# Profile
# ══════════════════════════════════════════════════════════════════════════════

@login_required
def profile_view(request):
    """View and edit the librarian profile."""
    user = request.user
    profile, _ = LibrarianProfile.objects.get_or_create(user=user)

    initial = {
        'username':     user.username,
        'email':        user.email,
        'full_name':    profile.full_name,
        'phone_number': profile.phone_number,
        'department':   profile.department,
    }

    if request.method == 'POST':
        form = ProfileForm(request.POST, initial=initial)
        if form.is_valid():
            data = form.cleaned_data
            new_username = data['username']

            # Check for duplicate username
            if new_username != user.username and User.objects.filter(username=new_username).exclude(pk=user.pk).exists():
                form.add_error('username', 'This username is already taken.')
                return render(request, 'profile.html', {'form': form, 'profile': profile})

            # Update password if provided
            new_pw = data.get('new_password', '')
            if new_pw:
                user.set_password(new_pw)
                update_session_auth_hash(request, user)

            # Update user fields
            user.username = new_username
            user.email    = data.get('email', '')
            user.save()

            # Update profile fields
            profile.full_name    = data.get('full_name', '')
            profile.phone_number = data.get('phone_number', '')
            profile.department   = data.get('department', '')
            profile.save()

            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
    else:
        form = ProfileForm(initial=initial)

    return render(request, 'profile.html', {'form': form, 'profile': profile})


# ══════════════════════════════════════════════════════════════════════════════
# Manage Books (List with Search, Filter, Pagination)
# ══════════════════════════════════════════════════════════════════════════════

@login_required
def manage_view(request):
    """List all books with search, filtering, and pagination."""
    books = Book.objects.all().order_by('-id')

    # Search
    q = request.GET.get('q', '').strip()
    if q:
        books = books.filter(Q(title__icontains=q) | Q(book_id__icontains=q))

    # Filter by rating
    rating_filter = request.GET.get('rating', '')
    if rating_filter:
        try:
            books = books.filter(rating=int(rating_filter))
        except ValueError:
            pass

    # Filter by price range
    price_min = request.GET.get('price_min', '')
    price_max = request.GET.get('price_max', '')
    if price_min:
        try:
            books = books.filter(price__gte=float(price_min))
        except ValueError:
            pass
    if price_max:
        try:
            books = books.filter(price__lte=float(price_max))
        except ValueError:
            pass

    total_count = books.count()
    paginator   = Paginator(books, 10)
    page_obj    = paginator.get_page(request.GET.get('page', 1))

    return render(request, 'manage.html', {
        'page_obj':      page_obj,
        'q':             q,
        'rating_filter': rating_filter,
        'price_min':     price_min,
        'price_max':     price_max,
        'total_count':   total_count,
    })


# ══════════════════════════════════════════════════════════════════════════════
# Add Book
# ══════════════════════════════════════════════════════════════════════════════

@login_required
def add_book_view(request):
    """Add a new book to the catalog."""
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            book = form.save()
            messages.success(request, f'Book "{book.title}" added successfully!')
            return redirect('manage')
        else:
            messages.error(request, 'Please fix the errors highlighted below.')
    else:
        form = BookForm()

    return render(request, 'add_book.html', {'form': form})


# ══════════════════════════════════════════════════════════════════════════════
# Edit Book
# ══════════════════════════════════════════════════════════════════════════════

@login_required
def edit_book_view(request):
    """Render the edit form for a specific book."""
    book = get_object_or_404(Book, id=request.GET.get('bookid'))
    form = BookForm(instance=book)
    return render(request, 'edit-book.html', {'form': form, 'book': book})


@login_required
def edit_book(request):
    """Process the edit form submission."""
    if request.method == 'POST':
        book = get_object_or_404(Book, id=request.POST.get('bid'))
        form = BookForm(request.POST, request.FILES, instance=book)
        if form.is_valid():
            form.save()
            messages.success(request, f'Book "{book.title}" updated successfully!')
            return redirect('manage')
        else:
            messages.error(request, 'Please fix the errors highlighted below.')
            return render(request, 'edit-book.html', {'form': form, 'book': book})

    return redirect('manage')


# ══════════════════════════════════════════════════════════════════════════════
# Delete Book
# ══════════════════════════════════════════════════════════════════════════════

@login_required
def delete_book_view(request):
    """Delete a book after confirmation (handled via modal on front-end)."""
    book = get_object_or_404(Book, id=request.GET.get('bookid'))
    title = book.title
    book.delete()
    messages.success(request, f'Book "{title}" deleted successfully.')
    return redirect('manage')


# ══════════════════════════════════════════════════════════════════════════════
# Legacy redirect
# ══════════════════════════════════════════════════════════════════════════════

@login_required
def helloView(request):
    """Legacy endpoint — redirects to home."""
    return redirect('home')