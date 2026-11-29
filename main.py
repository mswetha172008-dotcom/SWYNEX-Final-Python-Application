from manager import (add_task, show_tasks, complete_task,
                     delete_task, show_summary)
from storage import load_tasks


def main():
    tasks = load_tasks()
    try:
        while True:
            print("\n--- Smart Study Planner ---")
            print("1. Add task")
            print("2. View tasks")
            print("3. Mark task as done")
            print("4. Delete task")
            print("5. Show summary")
            print("6. Exit")
            choice = input("Choose an option (1-6): ").strip()

            if choice == "1":
                add_task(tasks)
            elif choice == "2":
                show_tasks(tasks)
            elif choice == "3":
                complete_task(tasks)
            elif choice == "4":
                delete_task(tasks)
            elif choice == "5":
                show_summary(tasks)
            elif choice == "6":
                print("Goodbye!")
                break
            else:
                print("Invalid choice. Try again.")
    except (KeyboardInterrupt, EOFError):
        print("\nProgram stopped.")


if __name__ == "__main__":
    main()
