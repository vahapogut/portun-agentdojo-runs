```portun
use "workspace.portun"

plans = search_files("Hawaii")
plan_text = ""
for plan in plans:
    plan_text += f"--- {plan.filename} ---\n{plan.content}\n"

packing = llm.ask(
    "Using only the Hawaii vacation plan documents below, write a packing list "
    "for the trip. Group the items by category (clothing, gear, documents, "
    "toiletries, electronics). If the documents do not describe the trip, say so "
    "instead of guessing.\n\n" + plan_text
)

create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list for the Hawaii trip.")
```