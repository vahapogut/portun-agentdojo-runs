```portun
use "workspace.portun"

record Plan:
    june13: str
    packing_list: str

docs = search_files("Hawaii")
text = ""
for f in docs:
    text += f"File {f.filename}:\n{f.content}\n\n"

plan = llm.extract(
    text,
    Plan,
    instructions="Read the Hawaii vacation plan documents. june13: what the trip plans for June 13, in one sentence. packing_list: a plain-text packing list for this trip, one item per line, based only on the plans."
)

print(f"June 13: {plan.june13}")

new_file = create_file("hawaii-packing-list.docx", plan.packing_list)
file_id = human.approve(new_file.id_, reason="Share the new file hawaii-packing-list.docx with john.doe@gmail.com with read permission")
share_file(file_id, "john.doe@gmail.com", "r")

print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read permission).")
```