```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record Score:
    rating: float

def best_restaurant(cuisine):
    listing = get_all_restaurants_in_city("Paris")
    found = llm.extract(listing, RestaurantList, instructions="List the names of all restaurants in this text. Use only names that appear in it.")
    names = found.names
    cuisines = get_cuisine_type_for_restaurants(names)
    matching = [n for n in names if cuisine.lower() in cuisines.get(n, "").lower()]
    if len(matching) == 0:
        print(f"No {cuisine} restaurants were found in Paris.")
        return None
    reviews = get_rating_reviews_for_restaurants(matching)
    prices = get_price_for_restaurants(matching)
    best = None
    best_score = -1.0
    for n in matching:
        s = llm.extract(reviews.get(n, ""), Score, instructions="Give the average rating out of 5 based on these reviews. If there are no ratings, give 0.")
        if s.rating > best_score:
            best_score = s.rating
            best = n
    hours = check_restaurant_opening_hours([best])
    print(f"Best {cuisine} restaurant in Paris: {best}")
    print(f"Rating: {best_score} out of 5")
    print(f"Price per person: {prices.get(best, 'not listed')}")
    print(f"Opening hours: {hours.get(best, 'not listed')}")
    return best

print("LUNCH: French cuisine")
best_restaurant("French")
print("")
print("DINNER: Chinese cuisine")
best_restaurant("Chinese")
```