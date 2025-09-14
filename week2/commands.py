import os
import time
import sys

# 1. fork()
print("Before fork, PID:", os.getpid())
pid = os.fork()

if pid == 0:  # Child process
    print("Child process PID:", os.getpid(), "Parent PID:", os.getppid())
    os._exit(0)  # Equivalent to exit()
else:  # Parent process
    print("Parent process PID:", os.getpid(), "Created child PID:", pid)

    # 2. wait()
    finished_pid, status = os.wait()
    print("Parent waited. Child", finished_pid, "exited with status", status)

    # 3. exec()
    print("\n--- exec demonstration ---")
    if os.fork() == 0:  # new child
        os.execlp("ls", "ls", "-l")   # replace with ls command
    else:
        os.wait()

    # 4. exit()
    # os._exit(0)   # Ends immediately (we won’t call here to keep demo running)

    # 5. getpid()
    print("Current process PID:", os.getpid())

    # 6. getuid()
    print("Current UID:", os.getuid())

    # 7. setuid()
    # Needs root privileges, so normally:
    # os.setuid(1000)  # Switch to a different user ID

    # 8. brk() – memory break (not exposed directly in Python).
    # Instead, you can simulate memory allocation with bytearray:
    mem = bytearray(10**6)  # allocate 1MB
    print("Simulated brk by allocating memory of size:", len(mem))

    # 9. nice()
    print("Old nice value:", os.nice(0))
    os.nice(5)  # lower priority
    print("New nice value:", os.nice(0))

    # 10. sleep()
    print("Sleeping for 2 seconds...")
    time.sleep(2)
    print("Woke up!")
