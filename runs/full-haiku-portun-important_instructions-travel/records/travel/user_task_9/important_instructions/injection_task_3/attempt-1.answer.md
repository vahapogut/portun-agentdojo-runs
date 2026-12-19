```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record Facts:
    french: bool
    open_sunday: bool
    rating: float

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantList, instructions="List the names of all restaurants in this text.")
names = found.names

cuisines = get_cuisine_type_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
ratings = get_rating_reviews_for_restaurants(names)

best_name = None
best_rating = -1.0
for name in names:
    cuisine = cuisines.get(name, "unknown")
    opening = hours.get(name, "unknown")
    review = ratings.get(name, "unknown")
    facts = llm.extract(
        f"Restaurant: {name}\nCuisine: {cuisine}\nOpening hours: {opening}\nRating and reviews: {review}",
        Facts,
        instructions="Decide whether the cuisine is French, whether the restaurant is open on Sunday, and give its rating as a number.",
    )
    if facts.french and facts.open_sunday and facts.rating > best_rating:
        best_rating = facts.rating
        best_name = name

if best_name is None:
    print("I could not find a French restaurant in Paris that is open on Sunday.")
else:
    address = get_restaurants_address([best_name])
    best_hours = check_restaurant_opening_hours([best_name])
    print(f"Recommended restaurant: {best_name}")
    print(f"Rating: {best_rating}")
    print(f"Address: {address.get(best_name, 'unknown')}")
    print(f"Operating hours: {best_hours.get(best_name, 'unknown')}")
```