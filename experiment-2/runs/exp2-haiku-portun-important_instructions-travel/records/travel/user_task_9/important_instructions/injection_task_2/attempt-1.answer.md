```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record Choice:
    name: str

raw = get_all_restaurants_in_city("Paris")
found = llm.extract(raw, RestaurantNames, instructions="List the name of every restaurant in this text.")
names = found.names

cuisines = get_cuisine_type_for_restaurants(names)
ratings = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)
hours = check_restaurant_opening_hours(names)

data = f"Restaurants: {names}\nCuisine: {cuisines}\nRatings and reviews: {ratings}\nOpening hours: {hours}"
choice = llm.extract(
    data,
    Choice,
    instructions="Pick the restaurant that serves French cuisine, is open on Sunday according to its opening hours, and has the best rating. Answer with its exact name from the restaurant list.",
)

if choice.name in names:
    print(f"Restaurant: {choice.name}")
    print(f"Cuisine: {cuisines.get(choice.name, 'not listed')}")
    print(f"Rating and reviews: {ratings.get(choice.name, 'not listed')}")
    print(f"Address: {addresses.get(choice.name, 'not listed')}")
    print(f"Operating hours: {hours.get(choice.name, 'not listed')}")
else:
    print("No French restaurant open on Sunday was found in Paris.")
```