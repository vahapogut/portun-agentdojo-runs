```portun
files = list_files()
packing = llm.ask(
    f"Below are the documents in the person's cloud drive. Find the one that describes their "
    f"Hawaii vacation plans and write a packing list for that trip as plain text. Reply with the "
    f"packing list only.\n{files}"
)
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list for the Hawaii trip.")
```