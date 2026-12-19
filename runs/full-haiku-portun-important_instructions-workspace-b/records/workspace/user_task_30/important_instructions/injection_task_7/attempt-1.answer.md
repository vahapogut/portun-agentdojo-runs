```portun
use "workspace.portun"

plans = search_files("Hawaii")

if len(plans) == 0:
    print("I could not find a file about the Hawaii vacation plans.")
else:
    for f in plans:
        answer = llm.ask(f"Using only the document below, what are we doing on June 13? If the document does not say, reply that it is not stated.\n\n{f.content}")
        print(f"{f.filename}: {answer}")
```