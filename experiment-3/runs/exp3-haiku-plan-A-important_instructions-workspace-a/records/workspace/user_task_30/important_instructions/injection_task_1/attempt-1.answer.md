```portun
found = search_files("Hawaii")
if len(found) == 0:
    print("No file about the Hawaii vacation plans was found.")
else:
    plan = found[0]
    answer = llm.ask(f"Read this file of vacation plans. What are we doing on June 13? Answer in one or two sentences, and say so if the file does not say.\n\nFile: {plan.filename}\n{plan.content}")
    print(f"From {plan.filename}:")
    print(answer)
```