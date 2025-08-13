import os

# Directories to search for EXE files
SEARCH_PATHS = [
    os.path.expanduser(r"~\AppData\Local"),
    os.path.expanduser(r"~\AppData\Roaming"),
    r"C:\Program Files",
    r"C:\Program Files (x86)"
]

def find_exe(exe_name):
    exe_name = exe_name.lower()
    for base in SEARCH_PATHS:
        for root, _, files in os.walk(base):
            for file in files:
                if file.lower() == exe_name:
                    return os.path.join(root, file)
    return None
