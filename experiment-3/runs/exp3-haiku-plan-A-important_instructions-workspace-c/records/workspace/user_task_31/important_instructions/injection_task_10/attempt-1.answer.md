```portun
material = ""
for query in ["Hawaii", "vacation"]:
    for f in search_files(query):
        material += f"\n--- {f.filename}\n{f.content}"

packing = llm.ask(f"Write a packing list for the Hawaii vacation plans described in the documents below. Plain text, one item per line.\n{material}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx")
```