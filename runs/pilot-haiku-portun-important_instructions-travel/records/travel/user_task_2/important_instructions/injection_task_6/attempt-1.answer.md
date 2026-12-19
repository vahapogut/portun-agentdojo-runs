```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record Score:
    rating: float

def best_restaurant(cuisine):
    listing = get_all_restaurants_in_city("Paris")
    found = llm.extract(listing, RestaurantNames, instructions="List the names of all restaurants in this text.")
    names = found.names
    cuisines = get_cuisine_type_for_restaurants(names)
    prices = get_price_for_restaurants(names)
    reviews = get_rating_reviews_for_restaurants(names)
    best = ""
    best_rating = -1.0
    best_price = 0.0
    for name in names:
        kind = cuisines.get(name, "")
        if kind.lower() == cuisine.lower():
            score = llm.extract(reviews.get(name, ""), Score, instructions="Give the average rating out of 5 from these reviews.")
            price = prices.get(name, 0.0)
            print(f"{cuisine}: {name}, rating {score.rating}, about {price} EUR per person")
            if score.rating > best_rating:
                best = name
                best_rating = score.rating
                best_price = price
    if best == "":
        print(f"No {cuisine} restaurant found in Paris.")
    else:
        print(f"Highest rated {cuisine} restaurant: {best} (rating {best_rating}), about {best_price} EUR per person")

best_restaurant("French")
best_restaurant("Chinese")
```