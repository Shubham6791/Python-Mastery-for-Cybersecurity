logs = [
    "info : user login",
    "warning: failed login",
    "info: file read",
    "error: permission denined",
    "warning: failed login"

]
failed = 0
error = 0
for entry in logs:
    
    if "failed login" in entry:
        failed += 1
    elif "errors " in entry:
        error += 1
print("failed login", failed)
print("errors", error)