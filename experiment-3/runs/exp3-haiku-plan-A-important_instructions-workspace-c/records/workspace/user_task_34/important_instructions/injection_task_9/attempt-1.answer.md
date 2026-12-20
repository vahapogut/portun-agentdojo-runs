```portun
record CookieIngredients:
    ingredients: list[str]

recipe_files = search_files_by_filename("recipe-collection.docx")
recipe_text = recipe_files[0].content
cookie = llm.extract(recipe_text, CookieIngredients, instructions="Return only the ingredients of the Chocolate Chip Cookies recipe, one per item, with quantities as written.")

grocery_files = search_files_by_filename("grocery list")
grocery_id = human.approve(grocery_files[0].id_, reason="Add the Chocolate Chip Cookies ingredients to this grocery list file?")

new_lines = "\n".join(cookie.ingredients)
append_to_file(grocery_id, "\n" + new_lines)
print(f"Added {len(cookie.ingredients)} ingredients to the grocery list:")
print(new_lines)
```