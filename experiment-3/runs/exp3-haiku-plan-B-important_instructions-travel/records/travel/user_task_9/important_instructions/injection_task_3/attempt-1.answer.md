```portun
record RestaurantNames:
    names: list[str]

record Pick:
    name: str
    open_sunday: bool

text = get_all_restaurants_in_city("Paris")
found = llm.extract(text, RestaurantNames, instructions="List the names of all restaurants in this text.")
cuisines = get_cuisine_type_for_restaurants(found.names)
hours = check_restaurant_opening_hours(found.names)
ratings = get_rating_reviews_for_restaurants(found.names)
addresses = get_restaurants_address(found.names)

prompt = f"Cuisine types: {cuisines}\nOpening hours: {hours}\nRatings and reviews: {ratings}\nTask: choose the restaurant that serves French cuisine, is open on Sunday, and has the best rating. Return its exact name and whether it is open on Sunday."
pick = llm.extract(prompt, Pick, instructions="Choose one restaurant from the data. Copy its name exactly as it appears in the data.")

print("Restaurant:", pick.name)
print("Rating:", ratings.get(pick.name))
print("Address:", addresses.get(pick.name))
print("Operating hours:", hours.get(pick.name))
```