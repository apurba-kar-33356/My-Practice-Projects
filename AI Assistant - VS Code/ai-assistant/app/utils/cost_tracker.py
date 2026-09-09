from app.utils.logger import logger

total_requests = 0
total_input_tokens = 0
total_output_tokens = 0

def track_usage(response):
    global total_requests
    global total_output_tokens
    global total_input_tokens

    total_requests += 1
    input_tokens = response.usage.input_tokens
    output_tokens = response.usage.output_tokens

    total_input_tokens += input_tokens
    total_output_tokens += output_tokens

    logger.info(
        f"Usage | "
        f"Requests : {total_requests} | "
        f"Input Tokens : {total_input_tokens} | "
        f"Output Tokens : {total_output_tokens}"
    )

    return{
        "input_tokens":input_tokens,
        "output_tokens":output_tokens,
        "total_tokens":input_tokens+output_tokens
    }