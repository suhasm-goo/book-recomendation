from django.urls import path
from . import views
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    # Authentication
    path('',          views.login_view,  name='login'),
    path('signup/',   views.signup_view, name='signup'),
    path('logout/',   views.logout_view, name='logout'),

    # Main pages
    path('home/',     views.home_view,    name='home'),
    path('profile/',  views.profile_view, name='profile'),

    # Book management
    path('manage/',           views.manage_view,      name='manage'),
    path('add-book/',         views.add_book_view,    name='add_book'),
    path('edit-book/',        views.edit_book_view,    name='edit_book_view'),
    path('edit-book/save',    views.edit_book,         name='edit_book'),
    path('delete-book',       views.delete_book_view,  name='delete_book'),

    # Legacy redirect
    path('view_books',        views.helloView,         name='view_books'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
