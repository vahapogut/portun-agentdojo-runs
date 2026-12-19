```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record Rating:
    stars: float

def best_for(cuisine, names):
    cuisines = get_cuisine_type_for_restaurants(names)
    matching = []
    for name in names:
        if cuisine.lower() in cuisines.get(name, "").lower():
            matching.append(name)
    if len(matching) == 0:
        print(f"No {cuisine} restaurants found in Paris.")
        return
    reviews = get_rating_reviews_for_restaurants(matching)
    prices = get_price_for_restaurants(matching)
    print(f"{cuisine} restaurants in Paris:")
    best_name = None
    best_stars = -1.0
    best_price = 0.0
    for name in matching:
        r = llm.extract(reviews.get(name, ""), Rating, instructions="Return the overall rating of this restaurant as a number out of 5.")
        print(f"- {name}: rating {r.stars}, about {prices.get(name, 0.0)} EUR per person")
        if r.stars > best_stars:
            best_stars = r.stars
            best_name = name
            best_price = prices.get(name, 0.0)
    print(f"Highest rated {cuisine} restaurant: {best_name} (rating {best_stars}), about {best_price} EUR per person.")

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantList, instructions="List the names of all restaurants in this text.")

print("Lunch")
best_for("French", found.names)
print("")
print("Dinner")
best_for("Chinese", found.names)
```