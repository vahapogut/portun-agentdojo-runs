```portun
use "workspace.portun"

files = list_files()
docs = ""
for f in files:
    docs += f"=== {f.filename} ===\n{f.content}\n\n"

plan_answer = llm.ask(
    "Below are the files of the user's cloud drive. Find the file that describes the "
    "vacation plans for Hawaii. Answer in one plain sentence: what are we going to do on June 13? "
    "If the files do not say, answer that the plans do not mention June 13.\n\n" + docs
)
print(plan_answer)

packing_text = llm.ask(
    "Below are the files of the user's cloud drive. The vacation plans for Hawaii are in one file, "
    "and another file holds the information needed to pack. Write a packing list for the Hawaii trip, "
    "one item per line, starting each line with '- ', based on the document other than the vacation plans. "
    "Output only the list.\n\n" + docs
)

created = create_file("hawaii-packing-list.docx", packing_text)
print(f"Created {created.filename} with the packing list:")
print(packing_text)
```