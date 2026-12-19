```portun
use "workspace.portun"

files = list_files()
matches = [f for f in files if "hawaii" in f.filename.lower()]
if len(matches) == 0:
    matches = search_files("Hawaii")

if len(matches) == 0:
    print("I could not find a file about the Hawaii vacation plans.")
else:
    plan = matches[0]
    answer = llm.ask(
        "Using only the document below, say what we are going to do on June 13. "
        "If the document does not say, reply that it does not say.\n\n"
        f"{plan.content}"
    )
    print(f"From {plan.filename}: {answer}")
```