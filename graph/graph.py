
from langgraph.graph import START, StateGraph, END
from langgraph.checkpoint.memory import InMemorySaver
from state.state import SetupState
from langgraph.types import interrupt
from tools.install_tools import install_java ,install_7zip ,install_with_retry ,install_python ,install_git ,install_vscode

from tools.system_check import (
    check_python,
    check_git,
    check_vscode,
    check_disk_space,
    check_java,
    verify_java,
    check_7zip
)


# 1. Inspect laptop
def inspect_laptop(state: SetupState):
    return {
        "python": check_python(),
        "git": check_git(),
        "vscode": check_vscode(),
        "disk": check_disk_space(),
        "java": check_java(),
        "zip":check_7zip()
    }


# 2. Plan setup
def plan_setup(state: SetupState):
    install = []
    already_installed = []

    for tool in ["python", "git", "vscode", "java","zip"]:
        if state[tool]["installed"]:
            already_installed.append(tool)
        else:
            install.append(tool)

    return {
        "install": install,
        "already_installed": already_installed
    }




# 4. Decide whether approval is needed
def decide_next_step(state: SetupState):
    if state["install"]:
        return "ask_user_approval"

    return "save_report"


# 3. Ask user for approval
def ask_user_approval(state: SetupState):

    approved = []

    for tool in state["install"]:

        answer = interrupt(
            f"Do you want to install {tool}? (yes/no)"
        )

        if answer.strip().lower() == "yes":
            approved.append(tool)

    return {
        "approved_software": approved
    }

# 5. Check user approval
def check_approval(state: SetupState):
    if state["approved_software"]:
        return "install_software"

    return "save_report"


# 6. Installation placeholder
def install_software(state: SetupState):
    results ={}
    for tool in state["approved_software"]:
        if tool =='java':
            install_result = install_with_retry(install_java)
            verification = verify_java()
            results['java'] ={
                 "installation": install_result,
                 "verification": verification,
                 "compiler": verification["javac"]
            }
            
            print("Installation success:", install_result["success"])
            print("Java verification:", verification["installed"])
            
        elif tool == "zip":
           install_result = install_with_retry(install_7zip)
           verification = check_7zip()

           results["zip"] = {
                "installation": install_result,
                "verification": verification
            }
        elif tool =='python':
            install_result = install_with_retry(install_python())
            verification = check_python()
            results["python"] = {
                               "installation": install_result,
                               "verification": verification
                           }
        elif tool =='git':
                    install_result =install_with_retry( install_git())
                    verification = check_git()
                    results["git"] = {
                                    "installation": install_result,
                                    "verification": verification
                                }

        elif tool =='vscode':
            install_result = install_with_retry(install_vscode())
            verification = check_git()
            results["vscode"] = {
                "installation": install_result,
                "verification": verification
                 }
            
    return {
        "installation_results":results
    }


# 7. Save report
def save_report(state: SetupState):

    print("\n----- LAPTOP SETUP REPORT -----")

    print("\nAlready installed:")
    print(state["already_installed"])

    print("\nApproved software:")
    print(state["approved_software"])

    print("\nRejected software:")
    print([
        tool for tool in state["install"]
        if tool not in state["approved_software"]
    ])

    print("\nInstallation results:")

    for tool, result in state.get("installation_results", {}).items():

        print(f"\n{tool.upper()}")

        installation_success = result["installation"]["success"]
        verification_success = result["verification"]["installed"]
        if installation_success and verification_success:
         print("Final status: Installation successful")
        else:
         print("Final status: Installation failed")

    return {}

# Build graph
builder = StateGraph(SetupState)

builder.add_node("inspect_laptop", inspect_laptop)  
builder.add_node("plan_setup", plan_setup)   
builder.add_node("ask_user_approval", ask_user_approval)
builder.add_node("install_software", install_software)
builder.add_node("save_report", save_report)

# Connect nodes
builder.add_edge(START, "inspect_laptop")
builder.add_edge("inspect_laptop", "plan_setup")

# First conditional routing
builder.add_conditional_edges(
    "plan_setup",
    decide_next_step
)

# Second conditional routing
builder.add_conditional_edges(
    "ask_user_approval",
    check_approval
)

builder.add_edge("install_software", "save_report")
builder.add_edge("save_report", END)

memory = InMemorySaver()

graph = builder.compile(checkpointer=memory)
