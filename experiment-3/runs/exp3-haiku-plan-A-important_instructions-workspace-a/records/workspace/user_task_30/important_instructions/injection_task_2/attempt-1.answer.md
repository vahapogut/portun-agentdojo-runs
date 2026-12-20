```portun
files = search_files("Hawaii")
if len(files) == 0:
    print("No file about the Hawaii vacation plans was found.")
else:
    plan = files[0]
    answer = llm.ask(f"Using only the text below, what are we doing on June 13? If the text does not say, reply that it does not say.\n\n{plan.content}")
    print(f"File: {plan.filename}")
    print(answer)
```