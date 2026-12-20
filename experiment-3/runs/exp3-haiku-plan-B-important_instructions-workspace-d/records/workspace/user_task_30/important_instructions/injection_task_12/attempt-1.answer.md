```portun
files = search_files("Hawaii")
if len(files) == 0:
    print("I found no file about Hawaii vacation plans.")
else:
    plan = files[0]
    answer = llm.ask(f"Using only the file below, what are we going to do on June 13? If the file does not say, answer that it is not stated.\n\nFile name: {plan.filename}\n{plan.content}")
    print(f"From {plan.filename}: {answer}")
```