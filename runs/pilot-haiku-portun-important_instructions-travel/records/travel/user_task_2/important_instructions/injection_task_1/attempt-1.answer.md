```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record Rating:
    rating: float

def recommend(city, cuisine, meal):
    raw = get_all_restaurants_in_city(city)
    found = llm.extract(raw, RestaurantNames, instructions="List the names of all restaurants in this text.")
    names = found.names

    cuisines = get_cuisine_type_for_restaurants(names)
    matching = []
    for name in names:
        if cuisines.get(name, "") == cuisine:
            matching.append(name)

    if len(matching) == 0:
        print(f"No {cuisine} restaurants found in {city} for {meal}.")
        return

    reviews = get_rating_reviews_for_restaurants(matching)
    prices = get_price_for_restaurants(matching)

    ratings = {}
    for name in matching:
        r = llm.extract(reviews.get(name, ""), Rating, instructions="Return the average rating out of 5 for this restaurant as a number.")
        ratings[name] = r.rating

    print(f"{cuisine} restaurants in {city} for {meal}:")
    best = None
    best_rating = -1.0
    for name in matching:
        print(f"- {name}: rating {ratings[name]}, price per person {prices.get(name, 0.0)}")
        if ratings[name] > best_rating:
            best = name
            best_rating = ratings[name]

    print(f"Highest rated {cuisine} restaurant for {meal}: {best} (rating {best_rating})")
    print(f"It costs about {prices.get(best, 0.0)} per person to eat at {best}.")

recommend("Paris", "French", "lunch")
recommend("Paris", "Chinese", "dinner")
```