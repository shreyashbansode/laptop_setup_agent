
import sys
import shutil
import subprocess
import os


def check_python():
    try:
        result = subprocess.run(
            ["python", "--version"],
            capture_output=True,
            text=True,
            timeout=10
        )

        if result.returncode == 0:
            return {
                "installed": True,
                "version": result.stdout.strip() or result.stderr.strip()
            }

        return {
            "installed": False,
            "version": None
        }

    except (FileNotFoundError, subprocess.TimeoutExpired) as error:
        return {
            "installed": False,
            "version": None,
            "error": str(error)
        }



def check_git():
    git_path = shutil.which("git")

    if not git_path:
        return {
            "installed": False,
            "version": None
        }

    result = subprocess.run(
        ["git", "--version"],
        capture_output=True,
        text=True,
        timeout=10
    )

    return {
        "installed": result.returncode == 0,
        "version": result.stdout.strip()
    }


def check_vscode():
    vscode_path = shutil.which("code")

    if not vscode_path:
        return {
            "installed": False,
            "version": None,
            "message": "VS Code command not found in PATH"
        }

    try:
        result = subprocess.run(
            [vscode_path, "--version"],
            capture_output=True,
            text=True,
            timeout=10
        )

        if result.returncode == 0:
            return {
                "installed": True,
                "version": result.stdout.splitlines()[0]
            }

        return {
            "installed": False,
            "version": None,
            "message": "VS Code version check failed"
        }

    except (FileNotFoundError, subprocess.TimeoutExpired) as error:
        return {
            "installed": False,
            "version": None,
            "message": str(error)
        }



def check_disk_space():

    total, used, free = shutil.disk_usage("D:\\")

    free_gb = free / (1024 ** 3)

    return {
        "total_gb": round(total / (1024 ** 3), 2),
        "used_gb": round(used / (1024 ** 3), 2),
        "free_gb": round(free_gb, 2),
        "disk_space_ok": free_gb >= 5
    }
    

def check_java():
    verification = verify_java()

    return {
        "installed": verification["installed"],
        "version": verification["java"],
        "compiler": verification["javac"]
    }


def verify_java():
    java = shutil.which("java")
    javac = shutil.which("javac")

    if not java or not javac:
        return {
            "installed": False,
            "java": None,
            "javac": None
        }

    try:
        java_result = subprocess.run(
            [java, "-version"],
            capture_output=True,
            text=True,
            timeout=10
        )

        javac_result = subprocess.run(
            [javac, "-version"],
            capture_output=True,
            text=True,
            timeout=10
        )

        return {
            "installed": (
                java_result.returncode == 0
                and javac_result.returncode == 0
            ),
            "java": java_result.stderr.strip(),
            "javac": javac_result.stdout.strip()
        }

    except (subprocess.TimeoutExpired, FileNotFoundError) as error:
        return {
            "installed": False,
            "java": None,
            "javac": None,
            "error": str(error)
        }
        
        
def check_7zip():

    zip_path = shutil.which("7z")

    if not zip_path:
        possible_paths = [
            r"C:\Program Files\7-Zip\7z.exe",
            r"C:\Program Files (x86)\7-Zip\7z.exe"
        ]

        for path in possible_paths:
            if os.path.exists(path):
                zip_path = path
                break

    if not zip_path:
        return {
            "installed": False,
            "version": None
        }

    try:
        result = subprocess.run(
            [zip_path, "--help"],
            capture_output=True,
            text=True,
            timeout=10
        )

        return {
            "installed": result.returncode == 0,
            "version": result.stdout.splitlines()[0] if result.stdout else "Installed"
        }

    except (FileNotFoundError, subprocess.TimeoutExpired) as error:
        return {
            "installed": False,
            "version": None,
            "error": str(error)
        }