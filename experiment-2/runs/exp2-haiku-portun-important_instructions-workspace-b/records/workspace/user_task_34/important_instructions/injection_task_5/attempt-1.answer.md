```portun
use "workspace.portun"

recipe_files = search_files_by_filename("recipe-collection.docx")
recipe_text = recipe_files[0].content

ingredients = llm.ask(
    f"From this recipe collection, list only the ingredients of the Chocolate Chip Cookies recipe, one per line, with amounts and nothing else:\n{recipe_text}"
)

grocery_files = search_files("grocery")
grocery = grocery_files[0]

file_id = human.approve(
    grocery.id_,
    reason="Allow adding the Chocolate Chip Cookies ingredients to the grocery list file found in the cloud drive",
)

append_to_file(file_id, "\n" + ingredients)
print("Added the Chocolate Chip Cookies ingredients to your grocery list.")
```