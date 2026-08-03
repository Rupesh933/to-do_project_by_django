# ✅ TaskFlow — Django To-Do App

A clean, full-featured **To-Do list web application** built with **Django 6**. It demonstrates core Django concepts including models, views, URL routing, templates, and form handling — all in a modern, dark-themed UI.

---

## 📸 Features

| Feature | Description |
|---|---|
| ➕ Add Task | Create a new task from the bottom input bar |
| ✏️ Edit Task | Update any existing task in a dedicated edit page |
| ✅ Mark Done | Move a task to the "Completed" section |
| 🔄 Mark Undone | Restore a completed task back to Active |
| 🗑️ Delete Task | Permanently remove a task |
| 📊 Live Counters | See pending and completed task counts instantly |

---

## 🛠️ Tech Stack

- **Backend:** Python, Django 6.0
- **Database:** SQLite3 (built-in, no setup needed)
- **Frontend:** Vanilla HTML + CSS (no frameworks), Font Awesome icons, Google Fonts (Inter)
- **Template Engine:** Django Template Language (DTL)

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/Rupesh933/to-do_project_by_django
cd to-do_project_by_django
```

### 2. Create and Activate a Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate — Windows
venv\Scripts\activate

# Activate — macOS / Linux
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

`requirements.txt` installs:
```
asgiref==3.12.1
Django==6.0.7
sqlparse==0.5.5
tzdata==2026.3
```

### 4. Apply Database Migrations

Django uses **migrations** to translate your Python models into database tables.

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Run the Development Server

```bash
python manage.py runserver
```

Open your browser at **http://127.0.0.1:8000/**

> To run on a different port (e.g. 8005):
> ```bash
> python manage.py runserver 8005
> ```

---

## 📁 Project Structure

```
to_do_project_by_django/
│
├── manage.py                   # Django's command-line utility
├── requirements.txt            # Python dependencies
├── db.sqlite3                  # SQLite database (auto-created after migrate)
│
├── to_do_project/              # ← Project configuration package
│   ├── settings.py             # Global settings (DB, apps, templates, etc.)
│   ├── urls.py                 # Root URL dispatcher
│   └── views.py                # Home view (renders the task list)
│
├── to_do_app/                  # ← The main Django app
│   ├── models.py               # Task database model
│   ├── views.py                # CRUD logic (add, edit, delete, mark done)
│   ├── urls.py                 # App-level URL patterns
│   └── admin.py                # Django admin registration
│
└── templates/                  # HTML templates (DTL)
    ├── home.html               # Main page — task list + add form
    └── edit_task.html          # Edit task page
```

---

## 🧠 How Django Works — Core Concepts Explained

Understanding Django becomes much easier when you follow the **request lifecycle**:

```
Browser Request
     │
     ▼
  urls.py  ──►  views.py  ──►  models.py (DB)
                   │
                   ▼
              templates/
              (HTML response)
```

### 1. 📐 Models (`to_do_app/models.py`)

A **Model** is a Python class that maps to a database table. Django's ORM handles all the SQL for you.

```python
class Task(models.Model):
    task         = models.CharField(max_length=250)   # The task text
    is_completed = models.BooleanField(default=False) # Done or not?
    created_at   = models.DateTimeField(auto_now_add=True)
    updated_at   = models.DateTimeField(auto_now=True)
```

Each **field** becomes a **column** in the SQLite database. After defining or changing a model, you must run:

```bash
python manage.py makemigrations   # Generate migration file
python manage.py migrate          # Apply changes to DB
```

---

### 2. 🗺️ URLs (`urls.py` files)

Django uses two layers of URL configuration:

**Root URLs** (`to_do_project/urls.py`) — the main dispatcher:

```python
urlpatterns = [
    path('',      views.home,                 name='home'),
    path('todo/', include('to_do_app.urls')), # delegates to app urls
]
```

**App URLs** (`to_do_app/urls.py`) — specific routes for each feature:

```python
urlpatterns = [
    path('addTask/',               views.addTask,    name='addTask'),
    path('mark_done/<int:pk>/',    views.mark_done,  name='mark_done'),
    path('edit_task/<int:pk>/',    views.edit_task,  name='edit_task'),
    path('delete_task/<int:pk>/',  views.delete_task,name='delete_task'),
    path('mark_undone/<int:pk>/',  views.mark_undone,name='mark_undone'),
]
```

> `<int:pk>` is a **URL parameter** — it captures the task's primary key (ID) from the URL and passes it to the view function. For example, `/todo/delete_task/3/` would call `delete_task(request, pk=3)`.

---

### 3. 👁️ Views (`to_do_app/views.py`)

A **View** is a Python function that receives an HTTP request and returns an HTTP response. It contains all the business logic.

#### ➕ Add a Task

```python
def addTask(request):
    task = request.POST['task'].strip('')  # Get text from the form
    Task.objects.create(task=task)         # INSERT into DB
    return redirect('home')               # Send user back to home
```

#### ✅ Mark as Done / 🔄 Mark as Undone

```python
def mark_done(request, pk):
    task = Task.objects.get(pk=pk)   # SELECT task by ID
    task.is_completed = True         # Update the field
    task.save()                      # UPDATE in DB
    return redirect('home')
```

#### ✏️ Edit a Task

```python
def edit_task(request, pk):
    get_task = Task.objects.get(pk=pk)
    if request.method == 'POST':           # Form was submitted
        get_task.task = request.POST.get('task')
        get_task.save()
        return redirect('home')
    else:                                  # Page was just opened (GET)
        return render(request, 'edit_task.html', {'get_task': get_task})
```

#### 🗑️ Delete a Task

```python
def delete_task(request, pk):
    Task.objects.get(pk=pk).delete()  # DELETE from DB
    return redirect('home')
```

**Django ORM cheat sheet used in this project:**

| ORM Method | SQL Equivalent |
|---|---|
| `Task.objects.all()` | `SELECT * FROM task` |
| `Task.objects.get(pk=pk)` | `SELECT * FROM task WHERE id = pk` |
| `Task.objects.create(task=...)` | `INSERT INTO task ...` |
| `obj.save()` | `UPDATE task SET ...` |
| `obj.delete()` | `DELETE FROM task WHERE id = ...` |
| `Task.objects.filter(is_completed=False)` | `SELECT * WHERE is_completed = 0` |

---

### 4. 🧩 Templates (`templates/`)

Django templates are HTML files with special **template tags** (`{% %}`) and **variables** (`{{ }}`).

**Passing data from view to template:**

```python
# In views.py (home view)
context = {
    'tasks':          Task.objects.filter(is_completed=False),
    'completed_task': Task.objects.filter(is_completed=True),
}
return render(request, 'home.html', context)
```

**Using data in the template:**

```html
<!-- Loop over tasks -->
{% for task in tasks %}
    <span>{{ task.task }}</span>
{% endfor %}

<!-- Show today's date -->
{% now "l, jS F Y" %}

<!-- Reverse URL lookup (avoids hardcoding URLs) -->
<a href="{% url 'delete_task' task.pk %}">Delete</a>

<!-- CSRF token (required for every POST form) -->
<form method="post">
    {% csrf_token %}
    ...
</form>
```

> **`{% csrf_token %}`** is a Django security feature. It generates a hidden token in every form to prevent Cross-Site Request Forgery attacks. Django rejects any POST request that doesn't include it.

---

## 🔐 Django Admin Panel

Django ships with a powerful admin interface out of the box.

```bash
# Create a superuser account
python manage.py createsuperuser
```

Then visit **http://127.0.0.1:8000/admin/** and log in. The `Task` model is registered in `to_do_app/admin.py`, so you can view, add, edit, and delete tasks directly from the admin panel.

---

## 🔄 Full Request Lifecycle Example

**Scenario: User clicks "Delete" on Task #5**

```
1. Browser sends GET  →  /todo/delete_task/5/

2. Django checks to_do_project/urls.py
   → matches 'todo/', delegates to to_do_app/urls.py

3. Django checks to_do_app/urls.py
   → matches 'delete_task/<int:pk>/', calls delete_task(request, pk=5)

4. delete_task view runs:
   → Task.objects.get(pk=5).delete()  # Removes row from DB

5. redirect('home') sends browser to /

6. home view fetches all tasks, renders home.html

7. Browser receives and displays the updated page
```

---

## 📝 License

This project is open-source and free to use for learning and personal projects.
