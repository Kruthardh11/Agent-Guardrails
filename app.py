from agent.core import SimpleAgent
from agent.tools import search_docs, send_email

agent = SimpleAgent()

while True:
    user_input = input(">> ")

    result = agent.run(user_input)

    if result["type"] == "tool_call":
        tool = result["data"]["tool"]
        args = result["data"]["args"]

        if tool == "search_docs":
            print(search_docs(**args))

        elif tool == "send_email":
            print(send_email(**args))

    else:
        print(result["data"])