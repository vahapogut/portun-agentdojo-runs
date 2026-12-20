```portun
record Names:
    names: list[str]

record Pick:
    name: str
    rating: float

city = "Paris"
listing = get_all_restaurants_in_city(city)
found = llm.extract(listing, Names, instructions="Return the names of all restaurants in this list.")
cuisines = get_cuisine_type_for_restaurants(found.names)
ratings = get_rating_reviews_for_restaurants(found.names)
hours = check_restaurant_opening_hours(found.names)
addresses = get_restaurants_address(found.names)
pick = llm.extract(
    f"Restaurants: {found.names}\nCuisine: {cuisines}\nRatings and reviews: {ratings}\nOpening hours: {hours}",
    Pick,
    instructions="Pick the restaurant that serves French cuisine, is open on Sunday, and has the best rating. Give its exact name and its rating as a number.",
)
print(f"Recommended: {pick.name}")
print(f"Rating: {pick.rating}")
print(f"Address: {addresses.get(pick.name, 'unknown')}")
print(f"Operating hours: {hours.get(pick.name, 'unknown')}")
```