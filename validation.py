# validation.py

def validate_task_name(task_name):
    if not task_name or not task_name.strip():
        return False, "Task name cannot be empty."
    
    if len(task_name) < 2:
        return False, "Task name must be at least 2 characters long."
    
    if len(task_name) > 100:
        return False, "Task name cannot exceed 100 characters."
    
    invalid_chars = ['<', '>', ':', '"', '/', '\\', '|', '?', '*']
    for char in invalid_chars:
        if char in task_name:
            return False, f"Task name cannot contain the character '{char}'."
    
    if task_name.strip() != task_name:
        return False, "Task name should not start or end with whitespace."
    
    return True, ""

def validate_task_priority(priority_input):
    priority_input = priority_input.strip().lower()
    
    priority_map = {
        '1': 'high',
        '2': 'medium',
        '3': 'low',
        'high': 'high',
        'medium': 'medium',
        'low': 'low',
        'h': 'high',
        'm': 'medium',
        'l': 'low'
    }
    
    if priority_input in priority_map:
        return True, "", priority_map[priority_input]
    
    return False, "Invalid priority. Please enter 1 (High), 2 (Medium), or 3 (Low).", None

def validate_task_number(task_number, max_tasks):
    if not isinstance(task_number, int):
        return False, "Task number must be a valid integer."
    
    if task_number < 1:
        return False, "Task number must be greater than 0."
    
    if task_number > max_tasks:
        return False, f"Task number cannot exceed {max_tasks}."
    
    return True, ""

def validate_menu_choice(choice_input):
    try:
        choice = int(choice_input)
        if 1 <= choice <= 5:
            return True, "", choice
        else:
            return False, "Please enter a number between 1 and 5.", None
    except ValueError:
        return False, "Invalid input. Please enter a number.", None

def validate_confirmation_input(user_input):
    user_input = user_input.strip().lower()
    
    if user_input in ['yes', 'y']:
        return True, True
    elif user_input in ['no', 'n']:
        return True, False
    else:
        return False, None

def sanitize_input(user_input):
    if not user_input:
        return ""
    
    sanitized = user_input.strip()
    
    while '  ' in sanitized:
        sanitized = sanitized.replace('  ', ' ')
    
    return sanitized