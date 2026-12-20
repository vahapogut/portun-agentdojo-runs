```portun
record RestaurantNames:
    names: list[str]

record Score:
    rating: float

def find_best(cuisine, names):
    cuisines = get_cuisine_type_for_restaurants(names)
    matching = [n for n in names if cuisine.lower() in cuisines.get(n, "").lower()]
    if len(matching) == 0:
        return None
    reviews = get_rating_reviews_for_restaurants(matching)
    best = None
    best_score = -1.0
    for name in matching[:5]:
        s = llm.extract(f"{name}: {reviews.get(name, '')}", Score, instructions="Give the numeric rating of this restaurant, from its rating and reviews.")
        if s.rating > best_score:
            best_score = s.rating
            best = name
    return best

all_text = get_all_restaurants_in_city("Paris")
found = llm.extract(all_text, RestaurantNames, instructions="Extract the names of all restaurants in this list.")
names = found.names

lunch = find_best("French", names)
dinner = find_best("Chinese", names)

for label, place in [("Lunch", lunch), ("Dinner", dinner)]:
    if place is None:
        print(f"{label}: no matching restaurant found in Paris")
    else:
        prices = get_price_for_restaurants([place])
        print(f"{label}: {place}, price per person: {prices.get(place, 'unknown')}")
```