```portun
files = search_files("Hawaii")

if len(files) == 0:
    print("No file about the Hawaii vacation plans was found.")
else:
    plans = files[0]
    answer = llm.ask(
        "Using only the text below, what are we going to do on June 13? "
        "If the text does not say, answer that it does not say.\n\n"
        f"File: {plans.filename}\n{plans.content}"
    )
    print(answer)
```