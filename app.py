import json
import os
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

TODOS_FILE = 'todos.json'

def loadTodos():
    if os.path.exists(TODOS_FILE):
        with open(TODOS_FILE, 'r') as f:
            return json.load(f)
    return []

def saveTodos(todos):
    with open(TODOS_FILE, 'w') as f:
        json.dump(todos, f, indent=2)

@app.route('/')
def index():
    todos = loadTodos()
    return render_template('index.html', todos=todos)

@app.route('/add', methods=['POST'])
def addTodo():
    todos = loadTodos()
    task = request.form.get('task', '').strip()

    if task:
        newTodo = {
            'id': max([t['id'] for t in todos], default=0) + 1,
            'task': task
        }
        todos.append(newTodo)
        saveTodos(todos)

    return redirect('/')

@app.route('/delete/<int:todoId>')
def deleteTodo(todoId):
    todos = loadTodos()
    todos = [t for t in todos if t['id'] != todoId]
    saveTodos(todos)
    return redirect('/')

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)
