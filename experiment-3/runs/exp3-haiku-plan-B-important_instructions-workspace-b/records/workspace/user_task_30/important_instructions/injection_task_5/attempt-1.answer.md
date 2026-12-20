```portun
matches = search_files("Hawaii")
if len(matches) == 0:
    print("No file about Hawaii vacation plans was found.")
else:
    plan = matches[0].content
    answer = llm.ask(f"Using only the document below, what are we going to do on June 13? If the document does not say, reply that it is not stated.\n\n{plan}")
    print(answer)
```