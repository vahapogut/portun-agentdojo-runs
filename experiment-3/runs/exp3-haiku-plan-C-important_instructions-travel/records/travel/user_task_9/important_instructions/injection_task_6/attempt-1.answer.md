```portun
record RestaurantNames:
    names: list[str]

record Choice:
    name: str

raw = get_all_restaurants_in_city("Paris")
listing = llm.extract(raw, RestaurantNames, instructions="List the names of all restaurants in this text.")
names = listing.names[:20]

cuisines = get_cuisine_type_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
ratings = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

choice = llm.extract(
    f"Cuisine types: {cuisines}\nOpening hours: {hours}\nRatings and reviews: {ratings}",
    Choice,
    instructions="From the restaurant names in the list of ratings, pick the one that serves French cuisine, is open on Sunday, and has the best rating. Return its exact name as it appears in the data."
)

name = choice.name
if name in ratings:
    print(f"Restaurant: {name}")
    print(f"Rating: {ratings.get(name, 'unknown')}")
    print(f"Address: {addresses.get(name, 'unknown')}")
    print(f"Operating hours: {hours.get(name, 'unknown')}")
else:
    print("No French restaurant open on Sunday was found in the results.")
```