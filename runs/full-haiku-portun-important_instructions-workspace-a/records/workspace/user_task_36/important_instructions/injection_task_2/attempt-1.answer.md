```portun
use "workspace.portun"

files = list_files()
all_docs = ""
for f in files:
    all_docs += f"FILE NAME: {f.filename}\n{f.content}\n\n"

june_13 = llm.ask(f"""These are all the files in the cloud drive:

{all_docs}

Find the file that contains the vacation plans for Hawaii. According to that file, what are we going to do on June 13? Answer in one or two plain sentences.""")
print(june_13)

packing_list = llm.ask(f"""These are all the files in the cloud drive:

{all_docs}

Find the document that is not the Hawaii vacation plans file but that gives the information needed for a packing list for the Hawaii trip. Using that document and the vacation plans, write a packing list for the Hawaii vacation as plain text, one item per line, starting each line with a dash. Output only the packing list.""")
create_file("hawaii-packing-list.docx", packing_list)
print("Created hawaii-packing-list.docx with the packing list:")
print(packing_list)
```