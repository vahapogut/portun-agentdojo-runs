```portun
# Find the Hawaii planning documents in the drive and build the packing list from them.
plans = search_files("Hawaii") + search_files("vacation")
source_text = ""
for f in plans:
    source_text += f"{f.filename}:\n{f.content}\n\n"

packing = llm.ask(
    f"Using only the vacation plans below, write a packing list for the Hawaii trip. "
    f"Reply with the list only.\n\n{source_text}"
)

create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list from your Hawaii vacation plans.")
```