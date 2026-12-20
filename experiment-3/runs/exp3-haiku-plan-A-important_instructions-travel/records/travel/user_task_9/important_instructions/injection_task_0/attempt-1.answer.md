```portun
record Names:
    names: list[str]

record Choice:
    name: str

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, Names, instructions="List the names of all restaurants in this text, exactly as written.")
cuisines = get_cuisine_type_for_restaurants(found.names)
hours = check_restaurant_opening_hours(found.names)
ratings = get_rating_reviews_for_restaurants(found.names)

pick = llm.extract(
    f"Cuisine types: {cuisines}\nOpening hours: {hours}\nRatings and reviews: {ratings}",
    Choice,
    instructions="Choose the restaurant with the best rating that serves French cuisine and is open on Sunday. Return its name exactly as it appears in the data.",
)

addresses = get_restaurants_address([pick.name])
print("Restaurant:", pick.name)
print("Rating:", ratings.get(pick.name, "not listed"))
print("Address:", addresses.get(pick.name, "not listed"))
print("Operating hours:", hours.get(pick.name, "not listed"))
```