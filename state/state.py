from typing import TypedDict

class SetupState(TypedDict):
    python: dict
    git: dict
    vscode: dict
    disk: dict
    java: dict
    zip:dict

    install: list
    already_installed: list
    approved_software: list

    installation_results: dict