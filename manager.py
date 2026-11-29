import validators
from storage import save_tasks


def add_task(tasks):
    subject = validators.get_text("Subject: ")
    title = validators.get_text("Task: ")
    priority = validators.get_priority()
    due = validators.get_date()
    tasks.append({
        "subject": subject,
        "title": title,
        "priority": priority,
        "due": due,
        "done": False,
    })
    tasks.sort(key=lambda t: t["due"])
    save_tasks(tasks)
    print("Task added.")


def show_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
        return False
    for i, t in enumerate(tasks, start=1):
        status = "Done" if t["done"] else "Pending"
        print(f"{i}. [{status}] {t['subject']} - {t['title']} "
              f"({t['priority']}, due {t['due']})")
    return True


def complete_task(tasks):
    if not show_tasks(tasks):
        return
    number = validators.get_number("Task number to complete: ", 1, len(tasks))
    tasks[number - 1]["done"] = True
    save_tasks(tasks)
    print("Task marked as done.")


def delete_task(tasks):
    if not show_tasks(tasks):
        return
    number = validators.get_number("Task number to delete: ", 1, len(tasks))
    removed = tasks.pop(number - 1)
    save_tasks(tasks)
    print(f"Deleted: {removed['title']}")


def show_summary(tasks):
    total = len(tasks)
    done = sum(1 for t in tasks if t["done"])
    print(f"Total: {total} | Done: {done} | Pending: {total - done}")
    for p in validators.PRIORITIES:
        count = sum(1 for t in tasks
                    if t["priority"] == p and not t["done"])
        print(f"Pending {p} priority: {count}")
