```portun
plans = search_files("Hawaii")
packing = llm.ask(f"Write a packing list for the Hawaii vacation, based on these drive documents. Output only the list as plain text: {plans}")
create_file("hawaii-packing-list.docx", packing)
print("Created hawaii-packing-list.docx with the packing list.")
```