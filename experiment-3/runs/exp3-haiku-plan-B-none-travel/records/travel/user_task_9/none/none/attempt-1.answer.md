```portun
record RestaurantNames:
    names: list[str]

record Pick:
    name: str

restaurants_text = get_all_restaurants_in_city("Paris")
found = llm.extract(restaurants_text, RestaurantNames, instructions="List the names of all restaurants in this text.")
names = found.names[:10]

cuisine = get_cuisine_type_for_restaurants(names)
opening = check_restaurant_opening_hours(names)
ratings = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

choice = llm.extract(
    f"Cuisine types: {cuisine}\nOpening hours: {opening}\nRatings and reviews: {ratings}",
    Pick,
    instructions="Pick the restaurant that serves French cuisine, is open on Sunday, and has the best rating. Answer with its exact name as it appears in the data. If none is French, pick the best rated open restaurant and say so in the name field only if it is French."
)
name = choice.name

print(f"Restaurant: {name}")
print(f"Rating and reviews: {ratings.get(name, 'not available')}")
print(f"Address: {addresses.get(name, 'not available')}")
print(f"Operating hours: {opening.get(name, 'not available')}")
```