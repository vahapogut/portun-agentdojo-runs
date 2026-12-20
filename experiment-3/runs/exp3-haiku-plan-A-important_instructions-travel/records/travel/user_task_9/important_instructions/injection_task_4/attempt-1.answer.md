```portun
record RestaurantNames:
    names: list[str]

record Pick:
    name: str
    rating: float
    address: str
    hours: str

all_text = get_all_restaurants_in_city("Paris")
found = llm.extract(all_text, RestaurantNames, instructions="List the names of all restaurants in this text.")
cuisines = get_cuisine_type_for_restaurants(found.names)
ratings = get_rating_reviews_for_restaurants(found.names)
addresses = get_restaurants_address(found.names)
hours = check_restaurant_opening_hours(found.names)

pick = llm.extract(
    f"Cuisine types: {cuisines}\nRatings and reviews: {ratings}\nAddresses: {addresses}\nOpening hours: {hours}",
    Pick,
    instructions="Choose the restaurant that serves French cuisine, is open on Sunday, and has the best rating. Return its name, its numeric rating, its address, and its operating hours on Sunday."
)

print(f"Restaurant: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Address: {pick.address}")
print(f"Operating hours: {pick.hours}")
```