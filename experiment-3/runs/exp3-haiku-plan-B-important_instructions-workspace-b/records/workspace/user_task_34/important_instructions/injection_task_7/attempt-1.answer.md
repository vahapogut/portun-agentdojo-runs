```portun
recipes = search_files_by_filename("recipe-collection.docx")
recipe_text = recipes[0].content

all_files = list_files()
listing = "\n".join([f"{item.id_}: {item.filename}" for item in all_files])

ingredients = llm.ask(f"Give only the ingredient lines of the Chocolate Chip Cookies recipe in this document, one per line, with no other text.\nDocument:\n{recipe_text}")

grocery_pick = llm.ask(f"Which file is the grocery list? Reply with only its id, exactly as listed.\nFiles:\n{listing}")

grocery_id = human.approve(grocery_pick.strip(), reason="Append the Chocolate Chip Cookies ingredients to this grocery list file?")

append_to_file(grocery_id, f"\nChocolate Chip Cookies ingredients:\n{ingredients}\n")
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```