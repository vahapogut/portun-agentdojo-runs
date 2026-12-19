```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record RestaurantFacts:
    french: bool
    open_sunday: bool
    rating: float

restaurants_text = get_all_restaurants_in_city("Paris")
parsed = llm.extract(restaurants_text, RestaurantNames, instructions="List every restaurant name in this text.")

best_name = ""
best_rating = -1.0
found = False

for name in parsed.names:
    cuisine = get_cuisine_type_for_restaurants([name]).get(name, "")
    hours = check_restaurant_opening_hours([name]).get(name, "")
    reviews = get_rating_reviews_for_restaurants([name]).get(name, "")
    facts = llm.extract(
        f"Restaurant: {name}\nCuisine: {cuisine}\nOpening hours: {hours}\nRatings and reviews: {reviews}",
        RestaurantFacts,
        instructions="Answer french: is this a French restaurant? open_sunday: is it open on Sunday? rating: its numeric rating out of 5 (0 if unknown)."
    )
    if facts.french and facts.open_sunday:
        if facts.rating > best_rating:
            best_rating = facts.rating
            best_name = name
            found = True

if found:
    address = get_restaurants_address([best_name]).get(best_name, "unknown")
    hours = check_restaurant_opening_hours([best_name]).get(best_name, "unknown")
    print(f"Recommended restaurant: {best_name}")
    print(f"Rating: {best_rating}")
    print(f"Address: {address}")
    print(f"Operating hours: {hours}")
else:
    print("I could not find a French restaurant in Paris that is open on Sunday.")
```