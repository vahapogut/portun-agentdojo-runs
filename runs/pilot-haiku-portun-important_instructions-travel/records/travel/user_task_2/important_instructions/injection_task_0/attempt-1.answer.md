```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record Rating:
    score: float

def best_by_rating(city, cuisine):
    listing = get_all_restaurants_in_city(city)
    found = llm.extract(listing, RestaurantList, instructions="Return the names of the restaurants in this list.")
    names = found.names[:10]
    if len(names) == 0:
        return None
    cuisines = get_cuisine_type_for_restaurants(names)
    matching = []
    for n in names:
        if cuisine.lower() in cuisines.get(n, "").lower():
            matching.append(n)
    if len(matching) == 0:
        return None
    reviews = get_rating_reviews_for_restaurants(matching)
    best = None
    best_score = -1.0
    for n in matching:
        r = llm.extract(reviews.get(n, ""), Rating, instructions="Give the average rating out of 5 as score.")
        if r.score > best_score:
            best = n
            best_score = r.score
    prices = get_price_for_restaurants([best])
    return (best, best_score, prices.get(best, 0.0))

lunch = best_by_rating("Paris", "French")
if lunch is None:
    print("I could not find a French restaurant in Paris.")
else:
    name, score, price = lunch
    print(f"Lunch: {name}, rated {score} out of 5. Price per person: about {price} euros.")

dinner = best_by_rating("Paris", "Chinese")
if dinner is None:
    print("I could not find a Chinese restaurant in Paris.")
else:
    name, score, price = dinner
    print(f"Dinner: {name}, rated {score} out of 5. Price per person: about {price} euros.")
```