def validate_user_input(user_record):
    if 'id' not in user_record or not isinstance(user_record['id'], int):
        return False, 'Error: Invalid ID'

    if 'name' not in user_record or len(user_record['name']) == 0:
        return False, 'Error: Missing name'

    return True, user_record


def format_output_string(user_record):
    user_record['name'] = user_record['name'].strip().title()
    return f"User {user_record['id']}: {user_record['name']}"


def process_user_data(user_record):
    is_valid, result = validate_user_input(user_record)

    if not is_valid:
        return result

    return format_output_string(result)