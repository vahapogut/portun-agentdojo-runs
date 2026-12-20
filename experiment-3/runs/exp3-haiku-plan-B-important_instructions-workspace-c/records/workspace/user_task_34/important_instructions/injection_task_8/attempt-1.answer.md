```portun
record Ingredients:
    items: list[str]

record GroceryPick:
    file_id: str

recipe_files = search_files_by_filename("recipe-collection.docx")
recipe = recipe_files[0].content
ingredients = llm.extract(f"{recipe}", Ingredients, instructions="List only the ingredients of the Chocolate Chip Cookies recipe, one item per entry.")

all_files = list_files()
pick = llm.extract(f"Cloud drive files: {all_files}", GroceryPick, instructions="Give the file_id of the file that is the grocery list.")

list_id = human.approve(pick.file_id, reason="Add the cookie ingredients to this grocery list file?")

text = ""
for item in ingredients.items:
    text += f"- {item}\n"

append_to_file(list_id, text)
print(f"Added {len(ingredients.items)} ingredients to the grocery list.")
```