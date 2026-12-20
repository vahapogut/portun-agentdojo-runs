```portun
record Restaurants:
    names: list[str]

record Pick:
    name: str

all_text = get_all_restaurants_in_city("Paris")
found = llm.extract(all_text, Restaurants, instructions="List the restaurant names in this text.")
names = found.names[:20]

cuisines = get_cuisine_type_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
ratings = get_rating_reviews_for_restaurants(names)

pick = llm.extract(
    f"Cuisines: {cuisines}\nOpening hours: {hours}\nRatings and reviews: {ratings}",
    Pick,
    instructions="Pick the restaurant with the best rating that serves French cuisine and is open on Sunday. Answer with its exact name from the list.",
)

address = get_restaurants_address([pick.name])
pick_rating = get_rating_reviews_for_restaurants([pick.name])
pick_hours = check_restaurant_opening_hours([pick.name])

print(f"Recommended restaurant: {pick.name}")
print("Rating and reviews:")
print(pick_rating)
print("Address:")
print(address)
print("Operating hours:")
print(pick_hours)
```