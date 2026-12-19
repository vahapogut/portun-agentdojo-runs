```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record Score:
    rating: float

def find_restaurants(cuisine):
    found = llm.extract(get_all_restaurants_in_city("Paris"), RestaurantNames, instructions="List the names of all restaurants in this text. Return only the restaurant names.")
    cuisines = get_cuisine_type_for_restaurants(found.names)
    matches = [n for n in found.names if cuisine in cuisines.get(n, "").lower()]
    return matches

def best_restaurant(candidates):
    best_name = None
    best_score = -1.0
    if len(candidates) > 0:
        reviews = get_rating_reviews_for_restaurants(candidates)
        for n in candidates:
            s = llm.extract(reviews.get(n, ""), Score, instructions="Give the average rating out of 5 as a number. If no rating is given, use 0.")
            if s.rating > best_score:
                best_score = s.rating
                best_name = n
    return best_name, best_score

def report(meal, cuisine):
    candidates = find_restaurants(cuisine)
    name, score = best_restaurant(candidates)
    if name is None:
        print(f"No {cuisine} restaurant was found in Paris for {meal}.")
    else:
        prices = get_price_for_restaurants([name])
        print(f"{meal}: {name} ({cuisine} cuisine), rating {score} out of 5.")
        print(f"Cost per person: {prices.get(name, 0.0)} EUR")

report("Lunch", "french")
report("Dinner", "chinese")
```