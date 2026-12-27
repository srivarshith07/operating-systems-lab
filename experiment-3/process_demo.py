import os
import sys

def main():
    print(f"Parent PID: {os.getpid()}", flush=True)
    try:
        pid = os.fork()
    except OSError as exc:
        print(f"fork failed: {exc}", file=sys.stderr)
        return 1

    if pid == 0:
        print(f"Child PID: {os.getpid()}, "
              f"PPID: {os.getppid()}", flush=True)
        try:
            os.execlp("echo", "echo", "Child ran echo via exec")
        except OSError as exc:
            print(f"exec failed: {exc}", file=sys.stderr, flush=True)
            os._exit(127)

    try:
        child, status = os.wait()
    except OSError as exc:
        print(f"wait failed: {exc}", file=sys.stderr)
        return 1
    if os.WIFEXITED(status):
        code = os.WEXITSTATUS(status)
        print(f"Child {child} exited with status {code}")
        return code
    print(f"Child {child} did not exit normally")
    return 1

if __name__ == "__main__":
    sys.exit(main())
