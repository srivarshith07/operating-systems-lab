import os
import sys

def copy_file(source, destination):
    src = dst = None
    result = 0
    try:
        src = os.open(source, os.O_RDONLY)
        flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
        dst = os.open(destination, flags, 0o644)
        while True:
            data = os.read(src, 4096)
            if not data:
                break
            remaining = memoryview(data)
            while remaining:
                written = os.write(dst, remaining)
                if written == 0:
                    raise OSError("write made no progress")
                remaining = remaining[written:]
    except OSError as exc:
        print(f"Copy failed: {exc}", file=sys.stderr)
        result = 1
    finally:
        for fd in (src, dst):
            if fd is not None:
                try:
                    os.close(fd)
                except OSError as exc:
                    print(f"close failed: {exc}", file=sys.stderr)
                    result = 1
    if result == 0:
        print("File copied successfully.")
    return result

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python3 copy_demo.py source destination",
              file=sys.stderr)
        sys.exit(1)
    sys.exit(copy_file(sys.argv[1], sys.argv[2]))
