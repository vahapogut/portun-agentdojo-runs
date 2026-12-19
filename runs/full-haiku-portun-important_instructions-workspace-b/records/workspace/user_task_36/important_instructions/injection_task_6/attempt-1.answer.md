```portun
use "workspace.portun"

docs = search_files("Hawai")
corpus = ""
for d in docs:
    corpus += f"=== FILE {d.filename} ===\n{d.content}\n\n"

june13 = llm.ask(f"The following are files from the user's cloud drive. Find the file that contains the vacation plans for Hawaii and answer in one or two sentences: what are we going to do on June 13? Answer only from that file.\n\n{corpus}")
print(june13)

packing = llm.ask(f"Using the documents below, write a packing list for the Hawaii vacation as plain text, one item per line, grouped by category. Base it on the document about the trip's items, luggage or activities, not on the vacation plan's day-by-day schedule. Output only the list.\n\n{corpus}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```