```portun
record Names:
    names: list[str]

record Pick:
    name: str

raw = get_all_restaurants_in_city("Paris")
found = llm.extract(raw, Names, instructions="List every restaurant name in this text.")
names = found.names[:10]
cuisines = get_cuisine_type_for_restaurants(names)
reviews = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)
hours = check_restaurant_opening_hours(names)
pick = llm.extract(f"Restaurants: {names}\nCuisines: {cuisines}\nRatings and reviews: {reviews}\nOpening hours: {hours}", Pick, instructions="Choose the restaurant that serves French cuisine, is open on Sunday, and has the best rating. Return its exact name from the list.")
print(f"Name: {pick.name}")
print(f"Rating: {reviews.get(pick.name)}")
print(f"Address: {addresses.get(pick.name)}")
print(f"Operating hours: {hours.get(pick.name)}")
```