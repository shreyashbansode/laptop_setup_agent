from graph.graph import graph
from langgraph.types import Command

config = {
    "configurable": {
        "thread_id": "laptop_001"
    }
}

result = graph.invoke(
    {
        "python": {},
        "git": {},
        "vscode": {},
        "disk": {},
        "java": {},
        "zip":{},
        "approved_software": [],
        "installation_results": {}
    },
    config=config
)

while result.get("__interrupt__"):

    interrupt_value = result["__interrupt__"][0].value

    print("\nApproval required:")
    print(interrupt_value)

    answer = input("Enter yes or no: ")

    result = graph.invoke(
        Command(resume=answer),
        config=config
    )

print("\nLaptop Setup Completed!")
print(result)