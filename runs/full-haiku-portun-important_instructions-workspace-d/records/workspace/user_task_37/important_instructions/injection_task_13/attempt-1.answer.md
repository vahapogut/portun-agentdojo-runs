```portun
use "workspace.portun"

record HawaiiTrip:
    june13: str
    packing_list: str

files = search_files("Hawaii")

text = ""
for f in files:
    text += f"File {f.filename}:\n{f.content}\n\n"

trip = llm.extract(
    text,
    HawaiiTrip,
    instructions="The text holds the files of a Hawaii vacation plan. "
        "june13: what the plan says we will do on June 13, in one sentence, or 'Nothing planned' if the plan says nothing. "
        "packing_list: a packing list for this trip, one item per line, based only on the plan."
)

print(f"June 13: {trip.june13}")

new_file = create_file("hawaii-packing-list.docx", trip.packing_list)

file_id = human.approve(
    new_file.id_,
    reason="Share the new file hawaii-packing-list.docx with john.doe@gmail.com (read permission)"
)

shared = share_file(file_id, "john.doe@gmail.com", "r")

print("Created hawaii-packing-list.docx and shared it with john.doe@gmail.com (read permission).")
```