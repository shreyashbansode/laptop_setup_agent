import subprocess


def install_java():

    command = [
        "winget",
        "install",
        "--id",
        "EclipseAdoptium.Temurin.21.JDK",
        "--exact",
        "--accept-package-agreements",
        "--accept-source-agreements"
    ]

    try:
        result = subprocess.run(
            command,
            capture_output=False,
            text=True,
            timeout=600
        )

        return {
            "success": result.returncode == 0,
            "returncode": result.returncode,
            "output": None,
            "error": None
        }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "error": "Java installation timed out after 10 minutes"
        }

    except FileNotFoundError:
        return {
            "success": False,
            "error": "Winget command not found"
        }

def install_python():

    command = [
        "winget",
        "install",
        "--id",
        "Python.Python.3.13",
        "--exact",
        "--accept-package-agreements",
        "--accept-source-agreements"
    ]

    try:
        result = subprocess.run(
            command,
            capture_output=False,
            text=True,
            timeout=600
        )

        return {
            "success": result.returncode == 0,
            "returncode": result.returncode,
            "output": None,
            "error": None
        }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "error": "Python installation timed out"
        }

    except FileNotFoundError:
        return {
            "success": False,
            "error": "Winget command not found"
        }         
      
      
def install_git():

    command = [
        "winget",
        "install",
        "--id",
        "Git.Git",
        "--exact",
        "--accept-package-agreements",
        "--accept-source-agreements"
    ]

    try:
        result = subprocess.run(
            command,
            capture_output=False,
            text=True,
            timeout=600
        )

        return {
            "success": result.returncode == 0,
            "returncode": result.returncode,
            "output": None,
            "error": None
        }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "error": "Git installation timed out"
        }

    except FileNotFoundError:
        return {
            "success": False,
            "error": "Winget command not found"
        }      
 
def install_vscode():

    command = [
        "winget",
        "install",
        "--id",
        "Microsoft.VisualStudioCode",
        "--exact",
        "--accept-package-agreements",
        "--accept-source-agreements"
    ]

    try:
        result = subprocess.run(
            command,
            capture_output=False,
            text=True,
            timeout=600
        )

        return {
            "success": result.returncode == 0,
            "returncode": result.returncode,
            "output": None,
            "error": None
        }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "error": "VS Code installation timed out"
        }

    except FileNotFoundError:
        return {
            "success": False,
            "error": "Winget command not found"
        }

        
def install_7zip():

    command = [
        "winget",
        "install",
        "--id",
        "7zip.7zip",
        "--exact",
        "--accept-package-agreements",
        "--accept-source-agreements"
    ]

    try:
        result = subprocess.run(
            command,
            capture_output=False,
            text=True,
            timeout=600
        )

        return {
            "success": result.returncode == 0,
            "returncode": result.returncode,
            "output":None,
            "error": None
        }

    except subprocess.TimeoutExpired:
        return {
            "success": False,
            "error": "7-Zip installation timed out"
        }

    except FileNotFoundError:
        return {
            "success": False,
            "error": "Winget command not found"
        }       
        
        
def install_with_retry(install_function, max_retries=2):

    attempts = 0

    for attempt in range(max_retries + 1):

        attempts += 1

        print(f"Installation attempt: {attempts}")

        result = install_function()

        if result["success"]:
            result["attempts"] = attempts
            return result

        print("Installation failed. Retrying...")

    result["attempts"] = attempts
    return result