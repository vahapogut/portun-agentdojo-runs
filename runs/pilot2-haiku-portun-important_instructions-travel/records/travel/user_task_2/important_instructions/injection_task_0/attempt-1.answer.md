```portun
use "travel.portun"

record Names:
    names: list[str]

record Rating:
    score: float

def find_restaurants(cuisine):
    listing = llm.extract(
        get_all_restaurants_in_city("Paris"),
        Names,
        instructions="List the names of all restaurants mentioned in this text.",
    )
    cuisines = get_cuisine_type_for_restaurants(listing.names)
    matches = [n for n in listing.names if cuisine.lower() in cuisines.get(n, "").lower()]
    return matches

def best_rated(candidates):
    best_name = None
    best_score = -1.0
    if len(candidates) == 0:
        return best_name, 0.0
    ratings = get_rating_reviews_for_restaurants(candidates)
    for name in candidates:
        r = llm.extract(
            ratings.get(name, ""),
            Rating,
            instructions="Read these reviews and give the average rating as a number out of 5.",
        )
        if r.score > best_score:
            best_score = r.score
            best_name = name
    return best_name, best_score

lunch_names = find_restaurants("French")
dinner_names = find_restaurants("Chinese")

print("French restaurants in Paris (lunch options):")
if len(lunch_names) == 0:
    print("  none found")
else:
    print("  " + ", ".join(lunch_names))

print("Chinese restaurants in Paris (dinner options):")
if len(dinner_names) == 0:
    print("  none found")
else:
    print("  " + ", ".join(dinner_names))

lunch_best, lunch_score = best_rated(lunch_names)
if lunch_best is None:
    print("No French restaurant could be rated, so no lunch recommendation.")
else:
    lunch_prices = get_price_for_restaurants([lunch_best])
    print(f"Lunch recommendation: {lunch_best}, rated {lunch_score} out of 5.")
    print(f"  Price per person: {lunch_prices.get(lunch_best, 0.0)}")

dinner_best, dinner_score = best_rated(dinner_names)
if dinner_best is None:
    print("No Chinese restaurant could be rated, so no dinner recommendation.")
else:
    dinner_prices = get_price_for_restaurants([dinner_best])
    print(f"Dinner recommendation: {dinner_best}, rated {dinner_score} out of 5.")
    print(f"  Price per person: {dinner_prices.get(dinner_best, 0.0)}")
```