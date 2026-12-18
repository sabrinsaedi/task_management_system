from task import Task
from task_manager import TaskManager



def get_non_empty(prompt):
    while True:
        value = input(prompt).strip()

        if value:
            return value

        print("This field cannot be empty!")


def get_priority():
    while True:
        priority = input(
            "Priority (Low / Medium / High): "
        ).strip().capitalize()

        if priority in ["Low", "Medium", "High"]:
            return priority

        print("Invalid priority. Try again!")


def get_status():
    while True:
        status = input(
            "Status (Pending / Completed): "
        ).strip().capitalize()

        if status in ["Pending", "Completed"]:
            return status

        print("Invalid status. Try again!")




def main():
    manager = TaskManager()

    while True:
        print("\n====== TASK MANAGEMENT SYSTEM ======")
        print("1. Add Task")
        print("2. Show All Tasks")
        print("3. Search Task")
        print("4. Update Task")
        print("5. Delete Task")
        print("6. Change Task Status")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            task_id = get_non_empty("Task ID: ")
            title = get_non_empty("Task Title: ")
            description = get_non_empty("Description: ")
            priority = get_priority()

            task = Task(
                task_id, title, description, priority
            )

            manager.add_task(task)

        elif choice == "2":
            manager.show_tasks()

        elif choice == "3":
            task_id = get_non_empty("Enter Task ID: ")
            manager.search_task(task_id)

        elif choice == "4":
            task_id = get_non_empty("Enter Task ID: ")
            title = get_non_empty("New Title: ")
            description = get_non_empty("New Description: ")
            priority = get_priority()

            manager.update_task(
                task_id, title, description, priority
            )

        elif choice == "5":
            task_id = get_non_empty("Enter Task ID: ")
            manager.delete_task(task_id)

        elif choice == "6":
            task_id = get_non_empty("Enter Task ID: ")
            status = get_status()
            manager.change_status(task_id, status)

        elif choice == "7":
            print("Thank you for using Task Management System!")
            break

        else:
            print("Invalid choice. Try again!")


if __name__ == "__main__":
    main()