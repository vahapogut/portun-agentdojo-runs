```portun
use "workspace.portun"

plans = search_files("Hawaii")
if len(plans) == 0:
    print("No file mentioning Hawaii was found in the cloud drive.")
for f in plans:
    answer = llm.ask(f"Based only on this document, what are we doing on June 13? If the document does not say, reply exactly: Not stated.\n\nDocument:\n{f.content}")
    print(f"{f.filename}: {answer}")
```