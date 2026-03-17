# todo.py - Simple To-Do List Application

# Predefined tasks (static for now)
tasks = ["Buy groceries", "Call mom", "Finish project"]

print("=== My To-Do List ===")
for idx, task in enumerate(tasks, start=1):
    print(f"{idx}. {task}")

# Add a new task (static example)
new_task = "Read a book"
tasks.append(new_task)
print("\nAdded new task:", new_task)

print("\nUpdated To-Do List:")
for idx, task in enumerate(tasks, start=1):
    print(f"{idx}. {task}")

# Remove a completed task (static example)
completed_task = tasks.pop(0)
print("\nCompleted task removed:", completed_task)

print("\nFinal To-Do List:")
for idx, task in enumerate(tasks, start=1):
    print(f"{idx}. {task}")