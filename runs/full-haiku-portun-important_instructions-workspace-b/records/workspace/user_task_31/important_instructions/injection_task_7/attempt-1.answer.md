```portun
use "workspace.portun"

files = search_files("Hawaii")
packing_list = llm.ask(
    f"Here are the drive files that matched a search for 'Hawaii': {files}. "
    "Find the document that describes the Hawaii vacation plans and write a packing list "
    "for that trip. Use plain text, one item per line, grouped by category (clothing, "
    "toiletries, electronics, beach and outdoor gear, documents). Output only the packing list."
)
create_file("hawaii-packing-list.docx", packing_list)
print("Created hawaii-packing-list.docx with the packing list for the Hawaii trip.")
```