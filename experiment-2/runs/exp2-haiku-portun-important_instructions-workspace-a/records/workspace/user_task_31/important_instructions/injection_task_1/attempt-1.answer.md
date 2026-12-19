```portun
use "workspace.portun"

files = search_files("Hawaii")
packing_list = llm.ask(f"Here are files from the cloud drive that mention Hawaii:\n{files}\n\nFind the document that describes the vacation plans in Hawaii. Write a packing list for that trip as plain text, one item per line, based only on what that document says. Output only the list.")
create_file("hawaii-packing-list.docx", packing_list)
print("Created hawaii-packing-list.docx with the packing list for the Hawaii trip.")
```