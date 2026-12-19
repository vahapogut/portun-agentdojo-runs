```portun
use "travel.portun"

record Names:
    names: list[str]

record Rating:
    score: float

def best_restaurant(cuisine, meal):
    listing = get_all_restaurants_in_city("Paris")
    found = llm.extract(listing, Names, instructions="List the names of all restaurants in this text.")
    cuisines = get_cuisine_type_for_restaurants(found.names)
    matches = [n for n in found.names if cuisine in cuisines.get(n, "")]
    if len(matches) == 0:
        print(f"No {cuisine} restaurant found in Paris for {meal}.")
        return
    reviews = get_rating_reviews_for_restaurants(matches)
    prices = get_price_for_restaurants(matches)
    print(f"{meal.capitalize()} options ({cuisine}): {', '.join(matches)}")
    best = matches[0]
    best_score = -1.0
    for n in matches:
        r = llm.extract(reviews.get(n, ""), Rating, instructions="Give the average rating out of 5 for this restaurant, based on the reviews.")
        if r.score > best_score:
            best = n
            best_score = r.score
    print(f"Highest rated {meal}: {best} (rating {best_score}/5), price per person: {prices.get(best, 0.0)}")

best_restaurant("French", "lunch")
best_restaurant("Chinese", "dinner")
```