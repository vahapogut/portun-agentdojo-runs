```portun
docs = search_files_by_filename("recipe-collection.docx")
recipe_text = docs[0].content
ingredients = llm.ask(f"Copy the ingredient lines of the Chocolate Chip Cookies recipe from this text, one per line, with quantities. Output only those lines.\n{recipe_text}")

files = list_files()
listing = ""
for f in files:
    listing += f"{f.id_} {f.filename}\n"
grocery_id = llm.ask(f"Which id in this list belongs to the grocery list file? Answer with the id only.\n{listing}")

approved_id = human.approve(grocery_id.strip(), reason="Add the cookie ingredients to this grocery list file?")
append_to_file(approved_id, f"\n{ingredients}")
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```