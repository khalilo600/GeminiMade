
# The MVT Architecture

Django is based on the Model-View-Template (MVT) architecture. MVT is a software design pattern that’s a variation of the more familiar Model-View-Controller (MVC) pattern.

Here’s how it breaks down:

* **Model:** The model is the logical data structure behind the entire application and is represented by a database (generally a relational database such as MySql, Postgres). It is the data access layer. This is where you define your data models.
* **View:** The view is the user interface — what you see in your browser when you visit a website. It is the user-facing layer. In Django, views are Python functions or classes that receive a web request and return a web response.
* **Template:** The template is the presentation layer. It’s a static HTML file with some added syntax that allows you to inject dynamic data into it. The template is responsible for rendering the data from the model in the view.

In short, the MVT pattern in Django works like this: The user requests a resource, Django’s controller (the framework itself) routes the request to a view, the view interacts with a model to retrieve data, and the view renders a template with the data.
