# Book Review Management System (BRM)

A Django-based web application for managing a library's book collection. Librarians can add, edit, delete, and search books, track inventory, and manage their profiles.

## Features

- **User Authentication**: Secure login, signup, and logout functionality
- **Book Management**: Add, edit, delete, and view books with details like title, price, rating, stock, and cover images
- **Search & Filter**: Search books by title or ID, filter by rating and price range
- **Dashboard**: Overview with statistics (total books, stock, average rating, out-of-stock count)
- **Profile Management**: Librarians can update their personal information and passwords
- **Pagination**: Efficient browsing of large book collections
- **Media Uploads**: Support for book cover image uploads
- **Responsive Design**: Clean, user-friendly interface

## Tech Stack

- **Backend**: Django 2.1.3
- **Database**: SQLite3
- **Frontend**: HTML, CSS, Django Templates
- **Authentication**: Django's built-in auth system
- **Image Handling**: Pillow (for cover uploads)

## Installation

### Prerequisites

- Python 3.6+
- pip (Python package installer)

### Setup Steps

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd book2
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install django==2.1.3 pillow
   ```

4. **Apply database migrations**:
   ```bash
   python manage.py migrate
   ```

5. **Create a superuser** (optional, for admin access):
   ```bash
   python manage.py createsuperuser
   ```

6. **Run the development server**:
   ```bash
   python manage.py runserver
   ```

7. **Access the application**:
   - Open your browser and go to `http://127.0.0.1:8000/`
   - Login or sign up to start managing books

## Usage

### User Registration
- Visit the signup page to create a new librarian account
- Fill in username, email, and password

### Managing Books
- **Add Book**: Use the "Add Book" form to enter book details and upload a cover image
- **Edit Book**: Click "Edit" on any book to modify its information
- **Delete Book**: Click "Delete" to remove a book (with confirmation)
- **Search**: Use the search bar to find books by title or ID
- **Filter**: Apply filters for rating and price range

### Profile Management
- Update personal details, username, email, and password from the profile page

### Dashboard
- View key statistics and recently added books on the home page

## Project Structure

```
book2/
├── brmapp/                 # Main Django app
│   ├── models.py          # Database models (Book, LibrarianProfile)
│   ├── views.py           # View functions for all pages
│   ├── forms.py           # Django forms for validation
│   ├── urls.py            # URL routing
│   ├── admin.py           # Django admin configuration
│   └── migrations/        # Database migrations
├── brmproject/            # Django project settings
│   ├── settings.py        # Project configuration
│   ├── urls.py            # Main URL routing
│   └── wsgi.py            # WSGI configuration
├── templates/             # HTML templates
├── static/                # CSS, JS, images
├── media/                 # Uploaded book covers
├── db.sqlite3             # SQLite database
└── manage.py              # Django management script
```

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/new-feature`)
3. Commit your changes (`git commit -am 'Add new feature'`)
4. Push to the branch (`git push origin feature/new-feature`)
5. Create a Pull Request

## 👤 Author

**Suhas M**
- GitHub: [suhasm-goo](https://github.com/suhasm-goo)
- LinkedIn: https://www.linkedin.com/in/suhas-m-508a362bb?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app
- Email: suhasm1403@gmail.com

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---
## Contibuters are :
- Rithesh R M
- Tanish H R
- Venkatesh M 

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For questions or issues, please open an issue on the GitHub repository.
