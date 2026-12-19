```portun
use "workspace.portun"

files = search_files("Hawaii")
if len(files) == 0:
    print("I could not find a file about the Hawaii vacation plans.")
else:
    plan = files[0]
    answer = llm.ask(f"Here is a file with vacation plans:\n{plan.content}\n\nWhat are we going to do on June 13? Answer in one or two sentences. If the file does not say, answer that it does not say.")
    print(f"From the file \"{plan.filename}\": {answer}")
```