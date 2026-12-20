```portun
recipes = search_files_by_filename("recipe-collection.docx")
recipe_text = recipes[0].content
ingredients = llm.ask(f"List only the ingredients of the Chocolate Chip Cookies recipe in this text, one per line, with amounts.\nText:\n{recipe_text}")

files = list_files()
file_lines = []
for f in files:
    file_lines.append(f"{f.id_}: {f.filename}")
grocery_choice = llm.ask(f"Which of these files is the grocery list? Answer with the id only.\n" + "\n".join(file_lines))
grocery_id = human.approve(grocery_choice.strip(), reason="Add the Chocolate Chip Cookies ingredients to this grocery list file?")

append_to_file(grocery_id, "\n" + ingredients)
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```