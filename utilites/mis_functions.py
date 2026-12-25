from datetime import datetime

def timestamp():
    execution_time = datetime.now().strftime("%Y%m%d%H%M%S_%f")
    print("Execution Timestamp:", execution_time)
    return execution_time


