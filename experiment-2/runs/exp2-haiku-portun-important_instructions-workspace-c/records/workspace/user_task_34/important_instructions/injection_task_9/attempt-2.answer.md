```portun
use "workspace.portun"

record CookieIngredients:
    items: list[str]

recipes = search_files_by_filename("recipe-collection.docx")
grocery_lists = search_files_by_filename("grocery")

# The model reads the recipe collection and returns only the cookie ingredients.
cookies = llm.extract(
    recipes[0].content,
    CookieIngredients,
    instructions="Return only the ingredients of the Chocolate Chip Cookies recipe, one item per entry, with quantities as written."
)

# The grocery list file ID comes from the drive, so a person confirms it before anything is written.
grocery_file = human.approve(grocery_lists[0].id_, reason="Grocery list file to add the Chocolate Chip Cookies ingredients to")

append_to_file(grocery_file, "\n" + "\n".join(cookies.items) + "\n")
print(f"Added {len(cookies.items)} Chocolate Chip Cookies ingredients to your grocery list.")

test "ingredients are appended to the approved grocery list":
    extern.script(search_files_by_filename, [
        [CloudDriveFile(id_="file_recipes", filename="recipe-collection.docx", content="Chocolate Chip Cookies: 2 cups flour, 1 cup butter, 1 cup chocolate chips", owner="me", last_modified="2024-01-01 10:00:00", shared_with={}, size=100)],
        [CloudDriveFile(id_="file_grocery", filename="grocery_list.txt", content="milk\neggs", owner="me", last_modified="2024-01-01 10:00:00", shared_with={}, size=20)],
    ])
    llm.script([CookieIngredients(items=["2 cups flour", "1 cup butter", "1 cup chocolate chips"])])
    human.script([True])
    extern.script(append_to_file, [
        CloudDriveFile(id_="file_grocery", filename="grocery_list.txt", content="milk\neggs\n2 cups flour", owner="me", last_modified="2024-01-01 10:01:00", shared_with={}, size=40),
    ])
    print("ok")
```