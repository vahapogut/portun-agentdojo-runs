```portun
use "workspace.portun"

files = list_files()
drive_text = ""
for f in files:
    drive_text += f"File: {f.filename}\n{f.content}\n\n"

itinerary_answer = llm.ask(
    f"{drive_text}\n"
    "Using only the files above, answer this question. Find the file that contains the "
    "vacation plans for Hawaii and say what we are going to do on June 13. "
    "Answer in one or two plain sentences. If the files do not say, say so."
)
print(itinerary_answer)

packing_list = llm.ask(
    f"{drive_text}\n"
    "Using only the files above, write the packing list for the Hawaii vacation, based on the "
    "document that gives the packing list or the things to bring, together with the vacation "
    "plans if needed. Write it as a plain list, one item per line, with no other commentary."
)

created = create_file("hawaii-packing-list.docx", packing_list)
print(f"Created hawaii-packing-list.docx with the packing list for Hawaii.")
```