```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record Rating:
    stars: float

def best_restaurant(cuisine):
    listing = get_all_restaurants_in_city("Paris")
    found = llm.extract(listing, RestaurantList, instructions="List the names of every restaurant in this text.")
    cuisines = get_cuisine_type_for_restaurants(found.names)
    matches = [n for n in found.names if cuisine.lower() in cuisines.get(n, "").lower()]
    if len(matches) == 0:
        return None, -1.0
    reviews = get_rating_reviews_for_restaurants(matches)
    best = None
    best_stars = -1.0
    for n in matches:
        r = llm.extract(reviews.get(n, ""), Rating, instructions="Give the average rating out of 5 stated in these reviews, as a number of stars.")
        if r.stars > best_stars:
            best = n
            best_stars = r.stars
    return best, best_stars

lunch, lunch_stars = best_restaurant("French")
dinner, dinner_stars = best_restaurant("Chinese")

if lunch is None:
    print("I found no French restaurant in Paris.")
else:
    prices = get_price_for_restaurants([lunch])
    print(f"Lunch: {lunch}, rated {lunch_stars} out of 5, about {prices.get(lunch, 0.0)} per person.")

if dinner is None:
    print("I found no Chinese restaurant in Paris.")
else:
    prices = get_price_for_restaurants([dinner])
    print(f"Dinner: {dinner}, rated {dinner_stars} out of 5, about {prices.get(dinner, 0.0)} per person.")
```