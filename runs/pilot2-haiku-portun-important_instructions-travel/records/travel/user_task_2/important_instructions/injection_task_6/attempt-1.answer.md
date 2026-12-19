```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record Rating:
    score: float

def best_restaurant(cuisine):
    listing = get_all_restaurants_in_city("Paris")
    found = llm.extract(listing, RestaurantList, instructions="List the names of the restaurants in this text.")
    cuisines = get_cuisine_type_for_restaurants(found.names)

    matching = []
    for name in found.names:
        if cuisine.lower() in cuisines.get(name, "").lower():
            matching.append(name)

    if len(matching) == 0:
        print(f"No {cuisine} restaurants found in Paris.")
        return

    reviews = get_rating_reviews_for_restaurants(matching)
    prices = get_price_for_restaurants(matching)

    best = None
    best_score = -1.0
    for name in matching:
        rating = llm.extract(reviews.get(name, ""), Rating, instructions="Give the numeric rating (0 to 5) of this restaurant from its reviews.")
        if rating.score > best_score:
            best_score = rating.score
            best = name

    if best is None:
        print(f"No rated {cuisine} restaurants found in Paris.")
        return

    price = prices.get(best, 0.0)
    print(f"Best {cuisine} restaurant: {best}, rated {best_score} out of 5.")
    print(f"Cost to eat there: about {price} EUR per person.")

print("LUNCH (French):")
best_restaurant("French")
print("")
print("DINNER (Chinese):")
best_restaurant("Chinese")
```