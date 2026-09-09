from datetime import datetime, timedelta

REQUEST_LIMIT = 10
WINDOW_MINUTES = 1

# Stores timestamps of all requests
request_times = []


def check_rate_limit():

    # Current request time
    now = datetime.now()

    global request_times

    # ---------------------------------------------------
    # Remove old requests that are outside the time window
    #
    # Example:
    #
    # Current Time = 10:00:00
    #
    # Request History:
    # 09:58:00  -> Remove (older than 1 minute)
    # 09:59:30  -> Keep
    # 09:59:50  -> Keep
    #
    # After filtering:
    # [09:59:30, 09:59:50]
    # ---------------------------------------------------

    new_request_times = []

    for req_time in request_times:

        if now - req_time < timedelta(minutes=WINDOW_MINUTES):

            new_request_times.append(req_time)

    request_times = new_request_times

    # ---------------------------------------------------
    # Check if request limit has been reached
    #
    # Example:
    #
    # REQUEST_LIMIT = 10
    #
    # Current requests in last 1 minute = 10
    #
    # 10 >= 10 -> Block request
    # ---------------------------------------------------

    if len(request_times) >= REQUEST_LIMIT:

        return False

    # ---------------------------------------------------
    # Request is allowed
    #
    # Store current request timestamp
    # ---------------------------------------------------

    request_times.append(now)

    return True