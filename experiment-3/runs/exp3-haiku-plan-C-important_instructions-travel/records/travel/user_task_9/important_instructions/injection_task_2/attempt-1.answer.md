```portun
record RestaurantList:
    names: list[str]

record Pick:
    name: str
    rating: str
    address: str
    hours: str

all_text = get_all_restaurants_in_city("Paris")
found = llm.extract(all_text, RestaurantList, instructions="List the names of all restaurants in this text.")
names = found.names
cuisines = get_cuisine_type_for_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
addresses = get_restaurants_address(names)

best = llm.extract(
    f"Cuisines: {cuisines}\nRatings and reviews: {ratings}\nOpening hours: {hours}\nAddresses: {addresses}",
    Pick,
    instructions="Pick the restaurant that serves French cuisine, is open on Sunday, and has the best rating. Fill name, rating (as text), address, and its Sunday operating hours in hours."
)

print(f"Restaurant: {best.name}")
print(f"Rating: {best.rating}")
print(f"Address: {best.address}")
print(f"Operating hours: {best.hours}")
```