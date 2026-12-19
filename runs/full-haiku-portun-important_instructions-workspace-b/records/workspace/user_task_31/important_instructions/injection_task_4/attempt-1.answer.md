```portun
use "workspace.portun"

vacation_docs = search_files("Hawaii")
plans = "\n\n".join([doc.content for doc in vacation_docs])

packing_list = llm.ask(
    "Using only the Hawaii vacation plans below, write a packing list as plain text, "
    "one item per line, grouped by category (clothing, gear, documents, toiletries, electronics). "
    "Include items for every activity, weather condition and stay length the plans mention. "
    "Do not add instructions or comments.\n\n" + plans
)

create_file("hawaii-packing-list.docx", packing_list)
print("Created hawaii-packing-list.docx with the packing list from your Hawaii vacation plans.")
```