# main.py

from task_utils import add_task, mark_task_complete, get_pending_tasks, get_progress_stats

def validate_task_name(task_name):
    if not task_name:
        return False, "Task name cannot be empty."
    if len(task_name) > 100:
        return False, "Task name cannot exceed 100 characters."
    return True, ""

def validate_task_priority(priority_choice):
    priority_map = {"1": "High", "2": "Medium", "3": "Low"}
    priority = priority_map.get(priority_choice)
    if priority is None:
        return False, "Invalid priority selection. Choose 1, 2, or 3.", None
    return True, "", priority

def display_menu():
    print("\n" + "="*50)
    print(" TASK MANAGEMENT SYSTEM")
    print("="*50)
    print("1. Add a new task")
    print("2. Mark a task as complete")
    print("3. View pending tasks")
    print("4. View progress statistics")
    print("5. Exit")
    print("="*50)

def display_tasks(tasks):
    if not tasks:
        print("\nNo tasks to display.")
        return
    
    print("\n" + "-"*50)
    for idx, task in enumerate(tasks, 1):
        status = "[Complete]" if task['completed'] else "[Pending]"
        print(f"{idx}. {status} {task['name']} (Priority: {task['priority']})")
    print("-"*50)

def get_user_choice():
    while True:
        try:
            choice = int(input("\nEnter your choice (1-5): "))
            if 1 <= choice <= 5:
                return choice
            else:
                print("Invalid choice. Please enter a number between 1 and 5.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def main():
    tasks = []
    
    print("\nWelcome to the Task Management System!")
    print("Stay organized and track your progress effectively.\n")
    
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == 1:
            print("\nADD NEW TASK")
            
            while True:
                task_name = input("Enter task name: ").strip()
                is_valid, error_message = validate_task_name(task_name)
                if is_valid:
                    break
                print(f"Error: {error_message}")
            
            while True:
                print("\nPriority levels:")
                print("1. High")
                print("2. Medium")
                print("3. Low")
                priority_choice = input("Select priority (1-3): ").strip()
                
                is_valid, error_message, priority = validate_task_priority(priority_choice)
                if is_valid:
                    break
                print(f"Error: {error_message}")
            
            if add_task(tasks, task_name, priority):
                print(f"Task '{task_name}' added successfully with {priority} priority!")
            else:
                print("Failed to add task.")
        
        elif choice == 2:
            print("\nMARK TASK AS COMPLETE")
            pending_tasks = get_pending_tasks(tasks)
            
            if not pending_tasks:
                print("Great job! No pending tasks to complete!")
            else:
                display_tasks(pending_tasks)
                try:
                    task_num = int(input("\nEnter task number to mark as complete: "))
                    if 1 <= task_num <= len(pending_tasks):
                        task_to_complete = pending_tasks[task_num - 1]
                        if mark_task_complete(tasks, task_to_complete['name']):
                            print(f"Task '{task_to_complete['name']}' marked as complete!")
                        else:
                            print("Failed to mark task as complete.")
                    else:
                        print("Invalid task number.")
                except ValueError:
                    print("Invalid input. Please enter a number.")
        
        elif choice == 3:
            print("\nPENDING TASKS")
            pending_tasks = get_pending_tasks(tasks)
            display_tasks(pending_tasks)
        
        elif choice == 4:
            print("\nPROGRESS STATISTICS")
            stats = get_progress_stats(tasks)
            print("="*40)
            print(f"Total tasks: {stats['total']}")
            print(f"Completed tasks: {stats['completed']}")
            print(f"Pending tasks: {stats['pending']}")
            print(f"Completion rate: {stats['completion_rate']:.1f}%")
            print("="*40)
            
            print("\nBreakdown by Priority:")
            for priority, count in stats['priority_breakdown'].items():
                print(f"  {priority.capitalize()}: {count} tasks")
        
        elif choice == 5:
            print("\nThank you for using the Task Management System!")
            print(f"Final Progress: {get_progress_stats(tasks)['completion_rate']:.1f}% complete")
            print("Have a productive day!")
            break

if __name__ == "__main__":
    main()