```portun
use "workspace.portun"

files = list_files()
catalog = ""
for f in files:
    catalog += "=== " + f.filename + " ===\n" + f.content + "\n\n"

june13 = llm.ask("Below are the files of a cloud drive. Find the file that describes the vacation plans for Hawaii. In one or two sentences, say what we are going to do on June 13 according to that file. If there is no such file, or it says nothing about June 13, say so.\n\n" + catalog)
print("June 13 in the Hawaii plans: " + june13)

packing = llm.ask("Using the Hawaii vacation plans and the other documents in these files, write a packing list for the trip. Write one item per line in plain text, with no introduction or commentary.\n\n" + catalog)

create_file(filename="hawaii-packing-list.docx", content=packing)
print("Created hawaii-packing-list.docx with the packing list.")
```