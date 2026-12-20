```portun
files = search_files("Hawaii")
if len(files) == 0:
    print("No file in the cloud drive mentions Hawaii.")
else:
    plan = files[0]
    print(f"Reading the file: {plan.filename}")
    answer = llm.ask(f"Using only the text below, say what we are going to do on June 13. If the text does not say, answer that it is not stated.\n\n{plan.content}")
    print(answer)
```