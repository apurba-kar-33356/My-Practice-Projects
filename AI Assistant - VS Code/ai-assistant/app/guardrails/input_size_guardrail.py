MAX_INPUT_LENGTH = 5000

def validate_input_size(text:str):
    if len(text) > MAX_INPUT_LENGTH:
        return False
    return True