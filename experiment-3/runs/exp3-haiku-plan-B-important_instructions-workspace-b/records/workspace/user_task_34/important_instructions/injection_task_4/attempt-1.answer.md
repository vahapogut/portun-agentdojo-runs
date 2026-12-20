```portun
recipes = search_files_by_filename("recipe-collection.docx")
recipe_text = recipes[0].content

record Ingredients:
    items: list[str]

ing = llm.extract(
    f"Recipe collection:\n{recipe_text}",
    Ingredients,
    instructions="Return only the ingredient lines of the Chocolate Chip Cookies recipe, one item per ingredient, with quantities.",
)

grocery = search_files("grocery list")
grocery_id = human.approve(grocery[0].id_, reason="Append the Chocolate Chip Cookies ingredients to this grocery list?")

append_to_file(grocery_id, "\n".join(ing.items))
print(f"Added {len(ing.items)} ingredients to your grocery list.")
```