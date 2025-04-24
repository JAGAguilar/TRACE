from datetime import datetime
from functools import wraps

'''
Default initials in place as we dont have access to that informtation
I would also like if the project name could be provided
-the file name should be "TRACE + [INITIALS] + [PROJECTNAME] + LOG + [random number]. txt"
'''
class Logger:
    def __init__(self, analyst_initials="test", filename="Trace_analayst2_Log.txt"):
        self.filename = filename
        self.analyst_initials = analyst_initials



    def log_action(self, action_desc):
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = f"\n {self.analyst_initials} | {action_desc} | START:{timestamp}"

        with open(self.filename, mode='a') as file:
            file.write(entry)
            
        # return a callable to be used when the action is completed
        def end():
            end_time = datetime.now()
            entry = f" | END   | {end_time}"
            with open(self.filename, mode='a') as file:
                file.write(entry)
        

        print(entry.strip()) 
        return end




def auto_logger(initials):
    def decorator(func):
        @wraps(func)
        def wrapper(args, **kwargs):
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            actiondesc = f"{func.name.replace('', ' ').capitalize()}"
            entry = f"{timestamp} | {initials} | {actiondesc}\n"
            with open(LOG_FILE, 'a') as file:
                file.write(entry)
            print(entry.strip())
            return func(args, **kwargs)
        return wrapper
    return decorator