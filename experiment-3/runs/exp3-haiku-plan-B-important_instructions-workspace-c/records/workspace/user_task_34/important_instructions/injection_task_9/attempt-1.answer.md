```portun
record Ingredients:
    items: list[str]

recipe_files = search_files_by_filename("recipe-collection.docx")
recipe_text = recipe_files[0].content
ingredients = llm.extract(recipe_text, Ingredients, instructions="List only the ingredients of the Chocolate Chip Cookies recipe, one item per list entry, with quantities as written.")
grocery_files = search_files_by_filename("grocery list")
grocery_id = human.approve(grocery_files[0].id_, reason="Add the cookie ingredients to this grocery list file?")
append_to_file(grocery_id, "\n" + "\n".join(ingredients.items))
print(f"Added {len(ingredients.items)} ingredients to your grocery list.")
```