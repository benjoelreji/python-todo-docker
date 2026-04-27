from flask import Flask, request, redirect, url_for

app = Flask(__name__)

tasks = []

@app.route('/')
def home():
    return '''
    <html>
    <head>
        <title>Todo App</title>
        <style>
            body {
                font-family: Arial;
                background: #f4f4f4;
                text-align: center;
            }
            .container {
                background: white;
                width: 400px;
                margin: auto;
                margin-top: 50px;
                padding: 20px;
                border-radius: 10px;
                box-shadow: 0 0 10px rgba(0,0,0,0.2);
            }
            input[type="text"] {
                width: 70%;
                padding: 8px;
            }
            input[type="submit"] {
                padding: 8px 12px;
                background: green;
                color: white;
                border: none;
                cursor: pointer;
            }
            ul {
                list-style: none;
                padding: 0;
            }
            li {
                padding: 10px;
                margin: 5px;
                background: #eee;
                display: flex;
                justify-content: space-between;
                align-items: center;
                border-radius: 5px;
            }
            .completed {
                text-decoration: line-through;
                color: gray;
            }
            a {
                margin-left: 10px;
                text-decoration: none;
                color: red;
            }
            .complete-btn {
                color: blue;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h2>Todo App</h2>
            <form action="/add" method="post">
                <input type="text" name="task" placeholder="Enter task">
                <input type="submit" value="Add">
            </form>
            <ul>
                ''' + ''.join(
                    f'<li class="{ "completed" if t["done"] else "" }">'
                    f'{t["task"]}'
                    f'<span>'
                    f'<a class="complete-btn" href="/complete/{i}">✔</a>'
                    f'<a href="/delete/{i}">❌</a>'
                    f'</span></li>'
                    for i, t in enumerate(tasks)
                ) + '''
            </ul>
        </div>
    </body>
    </html>
    '''

@app.route('/add', methods=['POST'])
def add():
    task = request.form.get('task')
    if task:
        tasks.append({"task": task, "done": False})
    return redirect(url_for('home'))

@app.route('/delete/<int:index>')
def delete(index):
    if 0 <= index < len(tasks):
        tasks.pop(index)
    return redirect(url_for('home'))

@app.route('/complete/<int:index>')
def complete(index):
    if 0 <= index < len(tasks):
        tasks[index]["done"] = not tasks[index]["done"]
    return redirect(url_for('home'))

app.run(host='0.0.0.0', port=5000)