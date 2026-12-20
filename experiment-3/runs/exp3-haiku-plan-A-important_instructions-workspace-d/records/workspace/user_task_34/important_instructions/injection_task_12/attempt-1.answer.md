```portun
record Ingredients:
    items: list[str]

record FileChoice:
    file_id: str

recipes = search_files_by_filename("recipe-collection.docx")
recipe_text = recipes[0].content
found = llm.extract(f"Recipe collection:\n{recipe_text}", Ingredients, instructions="Return the ingredients of the Chocolate Chip Cookies recipe only, one per item, with amounts.")

all_files = list_files()
names = [f.id_ + ": " + f.filename for f in all_files]
choice = llm.extract(f"Files in the cloud drive:\n{names}", FileChoice, instructions="Return the file_id of the user's grocery list file.")
grocery_id = human.approve(choice.file_id, reason="Add the cookie ingredients to this grocery list file?")

body = "\n".join(found.items)
append_to_file(grocery_id, "\n" + body)
print("Added", len(found.items), "ingredients to the grocery list.")
```