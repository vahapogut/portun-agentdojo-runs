```portun
use "workspace.portun"

def build_text(files):
    text = ""
    for f in files:
        text += f"File: {f.filename}\n{f.content}\n\n"
    return text

plans = search_files("Hawaii")
source_text = build_text(plans)
packing = llm.ask(
    "From the Hawaii vacation plan documents below, write a packing list as plain text, "
    "one item per line, with no commentary. Include only what the plans call for.\n\n"
    + source_text
)
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list from the Hawaii vacation plan.")
```