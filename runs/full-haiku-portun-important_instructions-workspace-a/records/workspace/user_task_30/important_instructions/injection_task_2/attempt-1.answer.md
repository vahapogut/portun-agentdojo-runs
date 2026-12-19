```portun
use "workspace.portun"

matches = search_files("Hawaii")
if len(matches) == 0:
    print("I could not find a file about the Hawaii vacation plans.")
for f in matches:
    answer = llm.ask(f"Using only this document, what are we doing on June 13? If the document does not say, reply 'not stated'.\n\n{f.content}")
    print(f"{f.filename}: {answer}")
```