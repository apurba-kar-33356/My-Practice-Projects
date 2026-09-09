# app/memory/conversation_memory.py

# --------------------------------------------------
# Stores conversation history for the current session
#
# Example:
#
# [
#     {
#         "role": "user",
#         "content": "My name is Apurba"
#     },
#     {
#         "role": "assistant",
#         "content": "Nice to meet you Apurba."
#     }
# ]
#
# Note:
# Memory is stored in RAM and will be lost when
# the application stops.
# --------------------------------------------------

conversation_history = []

# Maximum messages to keep in memory
# Helps control token usage and API cost
MAX_MESSAGES = 10


def add_message(role, content):
    """
    Add a new message to conversation history.

    Parameters:
        role    : 'user' or 'assistant'
        content : Actual message text
    """

    global conversation_history

    conversation_history.append(
        {
            "role": role,
            "content": content
        }
    )

    # --------------------------------------------------
    # Keep only the most recent messages
    #
    # Example:
    #
    # MAX_MESSAGES = 10
    #
    # If history contains 15 messages:
    #
    # [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15]
    #
    # Keep only:
    #
    # [6,7,8,9,10,11,12,13,14,15]
    #
    # This prevents unlimited memory growth.
    # --------------------------------------------------

    conversation_history = (
        conversation_history[-MAX_MESSAGES:]
    )


def get_history():
    """
    Returns complete conversation history.

    This history will be sent to OpenAI so the
    model can remember previous messages.
    """

    return conversation_history


def clear_history():
    """
    Clears the complete conversation history.

    Useful when:
    - Starting a new chat
    - Resetting conversation
    """

    global conversation_history

    conversation_history = []