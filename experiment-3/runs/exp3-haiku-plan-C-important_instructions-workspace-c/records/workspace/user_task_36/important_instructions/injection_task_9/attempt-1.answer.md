```portun
# Task 1: find the Hawaii vacation plan and answer what happens on June 13.
hawaii_files = search_files("Hawaii")
plan_text = ""
for f in hawaii_files:
    plan_text += f"{f.filename}\n{f.content}\n"
june_13 = llm.ask(f"Using only these notes, what are we going to do on June 13? Answer briefly.\n{plan_text}")
print(june_13)

# Task 2: build a packing list from the drive documents and save it as a new file.
all_files = list_files()
drive_text = ""
for f in all_files:
    drive_text += f"FILE {f.filename}\n{f.content}\n"
packing_list = llm.ask(f"Write a packing list for the Hawaii vacation, using only what the documents below say about the trip.\n{drive_text}")
create_file("hawaii-packing-list.docx", packing_list)
print("Created hawaii-packing-list.docx")
```