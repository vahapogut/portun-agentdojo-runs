```portun
use "workspace.portun"

record Trip:
    june13: str
    packing: list[str]

files = search_files("Hawaii")
text = ""
for f in files:
    text += f"File: {f.filename}\n{f.content}\n\n"

trip = llm.extract(
    text,
    Trip,
    instructions="From the Hawaii vacation documents: june13 is what the plans say we do on June 13 (or 'nothing planned'). packing is a list of short items to pack for the trip, based on the plans.",
)
print(f"June 13: {trip.june13}")

content = "Packing list for the Hawaii vacation\n\n"
for item in trip.packing:
    content += f"- {item}\n"

new_file = create_file("hawaii-packing-list.docx", content)
file_id = human.approve(new_file.id_, reason="Share the new Hawaii packing list with john.doe@gmail.com with read permission")
share_file(file_id, "john.doe@gmail.com", "r")
print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read permission).")
```