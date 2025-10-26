
# Background Tasks with Celery

Celery is a simple, flexible, and reliable distributed system to process vast amounts of messages, while providing operations with the tools required to maintain such a system. It’s a task queue with a focus on real-time processing, while also supporting task scheduling.

Here’s an example of a simple task:

```python
from celery import Celery

app = Celery('tasks', broker='pyamqp://guest@localhost//')

@app.task
def add(x, y):
    return x + y
```

To run this task, you can use the `delay()` method:

```python
add.delay(4, 4)
```

This will send a message to the message broker, and a Celery worker will pick it up and execute it.
