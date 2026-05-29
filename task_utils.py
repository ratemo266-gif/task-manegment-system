# task_utils.py

def add_task(tasks, task_name, priority="medium"):
    for task in tasks:
        if task['name'].lower() == task_name.lower():
            print(f"Task '{task_name}' already exists!")
            return False
    
    new_task = {
        'name': task_name,
        'completed': False,
        'priority': priority.lower()
    }
    
    tasks.append(new_task)
    return True

def mark_task_complete(tasks, task_name):
    for task in tasks:
        if task['name'].lower() == task_name.lower():
            if task['completed']:
                print(f"Task '{task_name}' is already marked as complete!")
                return False
            task['completed'] = True
            return True
    
    print(f"Task '{task_name}' not found!")
    return False

def get_pending_tasks(tasks):
    return [task for task in tasks if not task['completed']]

def get_completed_tasks(tasks):
    return [task for task in tasks if task['completed']]

def get_progress_stats(tasks):
    total_tasks = len(tasks)
    
    if total_tasks == 0:
        return {
            'total': 0,
            'completed': 0,
            'pending': 0,
            'completion_rate': 0.0,
            'priority_breakdown': {'high': 0, 'medium': 0, 'low': 0}
        }
    
    completed_tasks = len(get_completed_tasks(tasks))
    pending_tasks = len(get_pending_tasks(tasks))
    completion_rate = (completed_tasks / total_tasks) * 100
    
    priority_breakdown = {'high': 0, 'medium': 0, 'low': 0}
    for task in tasks:
        priority = task.get('priority', 'medium')
        if priority in priority_breakdown:
            priority_breakdown[priority] += 1
    
    return {
        'total': total_tasks,
        'completed': completed_tasks,
        'pending': pending_tasks,
        'completion_rate': completion_rate,
        'priority_breakdown': priority_breakdown
    }

def get_task_by_name(tasks, task_name):
    for task in tasks:
        if task['name'].lower() == task_name.lower():
            return task
    return None

def remove_task(tasks, task_name):
    for i, task in enumerate(tasks):
        if task['name'].lower() == task_name.lower():
            tasks.pop(i)
            return True
    return False