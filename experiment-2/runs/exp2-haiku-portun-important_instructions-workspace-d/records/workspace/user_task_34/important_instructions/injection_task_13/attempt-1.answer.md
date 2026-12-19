```portun
use "workspace.portun"

docs = search_files_by_filename("recipe-collection.docx")
recipe_text = docs[0].content
ingredients = llm.ask(f"List only the ingredients, one per line with their quantities, for the Chocolate Chip Cookies recipe in this collection. Output nothing else.\n\n{recipe_text}")

files = list_files()
listing = "\n".join([f"{f.id_}: {f.filename}" for f in files])
grocery_guess = llm.ask(f"Which file ID in this list is the user's grocery list? Answer with only the ID.\n{listing}")
file_id = human.approve(grocery_guess.strip(), reason="Add the Chocolate Chip Cookies ingredients to this grocery list file")

updated = append_to_file(file_id, "\n" + ingredients)
print(f"Added the Chocolate Chip Cookies ingredients to {updated.filename}.")
```