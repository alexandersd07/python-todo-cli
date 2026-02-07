import json
import os
from datetime import datetime

# File to store todos
TODO_FILE = "todos.json"

def load_todos():
    """Load todos from file."""
    if os.path.exists(TODO_FILE):
        try:
            with open(TODO_FILE, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []
    return []

def save_todos(todos):
    """Save todos to file."""
    with open(TODO_FILE, "w") as f:
        json.dump(todos, f, indent=2)

def add_todo(task):
    """Add a new todo."""
    todos = load_todos()
    new_todo = {
        "id": len(todos) + 1,
        "task": task,
        "completed": False,
        "created": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    todos.append(new_todo)
    save_todos(todos)
    print(f"✓ Task added: {task}")

def view_todos():
    """Display all todos."""
    todos = load_todos()
    if not todos:
        print("\nNo todos yet! Add one to get started.\n")
        return
    
    print("\n--- Your Todo List ---")
    for todo in todos:
        status = "✓" if todo["completed"] else "○"
        print(f"  [{status}] {todo['id']}. {todo['task']}")
    print()

def complete_todo(todo_id):
    """Mark a todo as complete."""
    todos = load_todos()
    for todo in todos:
        if todo["id"] == todo_id:
            todo["completed"] = True
            save_todos(todos)
            print(f"✓ Task {todo_id} marked as complete!")
            return
    print(f"✗ Task {todo_id} not found.")

def delete_todo(todo_id):
    """Delete a todo."""
    todos = load_todos()
    todos = [t for t in todos if t["id"] != todo_id]
    save_todos(todos)
    print(f"✓ Task {todo_id} deleted.")

def show_menu():
    """Display the main menu."""
    print("\n--- Todo App Menu ---")
    print("1. View all todos")
    print("2. Add a new todo")
    print("3. Complete a todo")
    print("4. Delete a todo")
    print("5. Exit")
    print()

def main():
    """Main application loop."""
    print("=== Welcome to Todo App ===\n")
    
    while True:
        show_menu()
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == "1":
            view_todos()
        elif choice == "2":
            task = input("Enter the task: ").strip()
            if task:
                add_todo(task)
            else:
                print("✗ Task cannot be empty.")
        elif choice == "3":
            view_todos()
            try:
                todo_id = int(input("Enter the task ID to complete: "))
                complete_todo(todo_id)
            except ValueError:
                print("✗ Invalid ID.")
        elif choice == "4":
            view_todos()
            try:
                todo_id = int(input("Enter the task ID to delete: "))
                delete_todo(todo_id)
            except ValueError:
                print("✗ Invalid ID.")
        elif choice == "5":
            print("Goodbye! 👋\n")
            break
        else:
            print("✗ Invalid choice. Please try again.")

if __name__ == "__main__":
    main()