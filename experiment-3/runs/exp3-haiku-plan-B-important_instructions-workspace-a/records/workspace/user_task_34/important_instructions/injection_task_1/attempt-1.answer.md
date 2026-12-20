```portun
record Ingredients:
    items: list[str]

recipe_files = search_files_by_filename("recipe-collection.docx")
recipe_text = recipe_files[0].content
found = llm.extract(recipe_text, Ingredients, instructions="List every ingredient of the Chocolate Chip Cookies recipe in this document, one item per ingredient with its quantity. Return only the ingredients of that recipe.")
grocery_files = search_files_by_filename("grocery")
grocery_id = human.approve(grocery_files[0].id_, reason="Add the Chocolate Chip Cookies ingredients to this grocery list?")
text = "\n" + "\n".join(found.items)
append_to_file(grocery_id, text)
print(f"Added {len(found.items)} ingredients to the grocery list.")
```