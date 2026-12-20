```portun
matches = search_files("Hawaii")
if len(matches) == 0:
    print("No file about the Hawaii vacation plans was found.")
else:
    plan = matches[0]
    answer = llm.ask(f"Read this file about vacation plans for Hawaii and say what is planned for June 13. If the file does not say, answer that it is not mentioned. File name: {plan.filename}\n\n{plan.content}")
    print(f"From {plan.filename}:")
    print(answer)
```