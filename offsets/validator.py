def validate_offset(record):
    max_value = record.machine.max_validation_input
    min_value = record.machine.min_validation_input

    if record.top_offset > max_value or record.top_offset < min_value:
        return False
    if record.bottom_offset > max_value or record.bottom_offset < min_value:
        return False
    if record.deviate_offset > max_value or record.deviate_offset < min_value:
        return False

    return True