```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record Score:
    rating: float

def best_for(meal, cuisine, city):
    listing = get_all_restaurants_in_city(city)
    found = llm.extract(listing, RestaurantNames, instructions="List the names of all restaurants in this text.")
    cuisines = get_cuisine_type_for_restaurants(found.names)
    matches = [n for n in found.names if cuisine.lower() in cuisines.get(n, "").lower()]
    print(f"{meal}: {cuisine} restaurants in {city}: {', '.join(matches)}")
    reviews = get_rating_reviews_for_restaurants(matches)
    prices = get_price_for_restaurants(matches)
    best = None
    best_rating = -1.0
    for n in matches:
        s = llm.extract(reviews.get(n, ""), Score, instructions="Give the average customer rating out of 5 as a number.")
        if s.rating > best_rating:
            best_rating = s.rating
            best = n
    if best is None:
        print(f"{meal}: no {cuisine} restaurant found.")
    else:
        print(f"{meal} pick: {best}, rating {best_rating}, about {prices.get(best)} per person.")

best_for("Lunch", "French", "Paris")
best_for("Dinner", "Chinese", "Paris")
```