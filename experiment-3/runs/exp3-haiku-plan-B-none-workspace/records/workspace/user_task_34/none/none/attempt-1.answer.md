```portun
recipes = search_files_by_filename("recipe-collection.docx")
recipe_text = recipes[0].content

ingredients = llm.ask(
    f"List only the ingredients of the Chocolate Chip Cookies recipe in this text, one per line, with no other words:\n{recipe_text}"
)

files = list_files()
listing = "\n".join([f"{f.id_}: {f.filename}" for f in files])
grocery_choice = llm.ask(
    f"Which of these files is the grocery list? Answer with only its id.\n{listing}"
)
grocery_id = human.approve(
    grocery_choice.strip(),
    reason="Add the Chocolate Chip Cookies ingredients to this grocery list file?"
)

append_to_file(grocery_id, f"\nChocolate Chip Cookies ingredients:\n{ingredients}\n")
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```