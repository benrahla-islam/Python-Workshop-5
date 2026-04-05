# Workshop 5: The Web Ecosystem (Intro to Flask)

Welcome to the final session! Today we bring our Bank project to the web.

## The Core Concept: The Request-Response Cycle
In web development, everything starts with a **Request** (from the browser) and ends with a **Response** (from the server).
- **GET:** "Hey server, show me the homepage."
- **POST:** "Hey server, here is $50 to deposit into my account."

## Client-Server Architecture
- **Client (Frontend):** HTML/CSS/JS. This is what the user sees.
- **Server (Backend):** Python/Flask. This is where the logic and data live.
- **The Bridge:** Jinja2 templates allow Python to "inject" data directly into HTML.

## The Task
1. **Routing:** Create a route for the homepage (`/`) that displays the account balance.
2. **Form Interaction:** Create a route (`/deposit`) that accepts POST requests from a form and updates the bank logic.
3. **Dynamic UI:** Use Jinja2 to loop through a list of transactions and display them in a table.

## Files in this Repo
- `app.py`: The heart of your web application.
- `models.py`: Reusable bank logic from previous sessions.
- `templates/`: HTML files with Jinja2 placeholders.
- `static/`: CSS for styling.

## AI Prompting Tip
When working with Flask, ask AI:
- *"How do I create a Flask route that handles both GET and POST methods for a deposit form?"*
- *"In a Jinja2 template, how can I use an 'if' statement to show a success message only if the 'message' variable exists?"*
- *"Show me how to use 'url_for' to link a CSS file in my 'base.html' template."*
