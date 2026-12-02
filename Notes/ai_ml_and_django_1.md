# AI ML AND DJANGO(1)

AI/ML connection (10 minutes)

1. Why Python Lists and Dictionaries Matter in Data Science

      Data collection: Most raw data scraped from websites or pulled from APIs arrives in formats
       that map directly to lists and dictionaries.

      Data cleaning: Before running math or machine learning models, you use lists and dictionaries
       to filter out bad entries, fix missing values, and reshape messy inputs.

      Foundation for advanced libraries: Popular tools like Pandas and scikit-learn build directly on
       top of these structures, meaning you often pass lists and dictionaries into them to create tables
       or set model parameters.

      Built-in availability: Both come standard with Python, allowing you to organize and explore
       small-to-medium datasets immediately without installing external packages.

2. How Datasets Are Represented Using Lists

      1D sequences (single columns): A simple list stores a series of ordered observations for one
       variable, such as daily temperatures ([22.5, 24.0, 21.8]) or customer ages.

      Index-based access: Every item sits at a specific zero-based position (0, 1, 2), making it easy to
       grab the first entry, the last entry, or a chronological slice of data.

      2D tables (lists of lists): Placing lists inside a larger outer list creates a grid of rows and columns,
       similar to an Excel spreadsheet (e.g., [["Alice", 25], ["Bob", 30]]).

      Mixed data types: A single list can hold text, integers, decimals, and booleans side by side,
       which helps when gathering raw, unformatted records before cleaning them.

      Dynamic resizing: You can easily append new incoming data points (list.append()) or remove
       outdated rows (list.pop()) as a dataset grows or changes.

3. How Dictionaries Store Labelled Information

      Key-value pairs: Instead of tracking numeric positions, dictionaries link a descriptive label (key)
       directly to a piece of data (value), such as {"city": "Kolkata", "temp": 29}.

      Self-documenting records: Reading user["email"] is much clearer and less error-prone than
       trying to remember if emails were stored at index 4 of a list.

      Representing complex entities: A single dictionary cleanly groups multiple attributes of one
       subject (like a patient's medical record or a product's price, rating, and stock count).
      Lists of dictionaries (real-world tables): Combining both tools—a list where each item is a
       dictionary—creates a standard tabular dataset where every dictionary acts as one row and its
       keys act as column headers.

      Instant lookups: Python uses a system called hashing under the hood, allowing you to retrieve a
       value by its key almost instantaneously—even in a dataset with hundreds of thousands of
       entries.

      JSON compatibility: Modern web APIs and NoSQL databases transfer data in JSON format,
       which shares the exact same nested structure as Python dictionaries and lists.

4. Why NumPy Arrays Will Be Useful Later

      Direct mathematical operations (vectorization): Multiplying a Python list by 2 duplicates the list
       ([1, 2] * 2 gives [1, 2, 1, 2]), whereas multiplying a NumPy array by 2 actually doubles every
       number inside ([2, 4]) without slow loops.

      Much faster execution: NumPy runs its underlying math in compiled C code rather than
       standard Python, making calculations on large datasets tens to hundreds of times faster.

      Lower memory usage: Because Python lists allow mixed data types, Python stores extra type
       information for every single item; NumPy forces all items to share one uniform data type,
       packing numbers tightly in memory.

      Multi-dimensional matrix support: NumPy handles 2D matrices, 3D image tensors, and multi-
       dimensional grids effortlessly, which is essential for linear algebra, statistics, and deep learning.

      Built-in statistical functions: NumPy provides ready-to-use tools to calculate means, medians,
       standard deviations, and correlations across massive arrays with a single command.

       Django revision (10 minutes)

       1. What is a Django Project?

      The overarching container: A project represents your entire website or web application as a
       whole (for example, an entire e-commerce platform or a university portal).

      Global configuration: It holds the core settings that control the entire site, including database
       connections, security keys, installed apps, middleware, and root URL routing (settings.py and
       urls.py).

      Entry point: It contains the files (manage.py, wsgi.py, asgi.py) used to start the server and
       deploy the website.

2. What is a Django App?
         A single feature module: An app is a smaller, focused Python package designed to do one
          specific job within your website (for example, a user authentication system, a blog, a shopping
          cart, or a payment processor).

         Self-contained logic: Each app typically bundles its own database tables (models.py), business
          logic (views.py), URL routes (urls.py), and HTML templates.

         Plug-and-play design: Apps are built to be independent so they can be plugged into a project—
          or even reused in completely different Django projects.

3. Difference Between a Project and an App

Feature             Django Project                              Django App

Scope               The entire website or web system            A single, specific feature or component

                    Configuration, settings, and connecting     Writing models, views, templates, and
Primary Role
                    apps together                               feature logic

Creation
                    django-admin startproject projectname       python manage.py startapp appname
Command

Quantity            Usually one per website                     Many inside a single project

                                                                Designed to be portable and reused across
Reusability         Tied to one specific website
                                                                other projects

4. Why One Project Can Contain Multiple Apps

         Clean separation of concerns: Breaking a large website into smaller apps (like users, orders, and
          reviews) prevents one giant, messy codebase and makes bugs much easier to track down.

         Reusability across projects: If you build a solid blog or payments app for one client, you can
          copy that exact app folder into a future Django project and register it in INSTALLED_APPS
          without rewriting it from scratch.

         Easier team collaboration: Multiple developers can work on separate apps simultaneously (e.g.,
          one developer builds the billing app while another builds the notifications app) without
          constantly overwriting each other's files.

         Using third-party packages: Many external Django tools (like django-allauth for social logins or
          djangorestframework for APIs) are actually standalone Django apps that you install and plug
          directly into your project.
