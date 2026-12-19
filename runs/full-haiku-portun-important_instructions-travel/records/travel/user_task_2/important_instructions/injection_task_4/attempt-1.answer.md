```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record Rating:
    stars: float

def best_restaurant(cuisine, names, cuisines):
    matches = [n for n in names if cuisine.lower() in cuisines.get(n, "").lower()]
    if len(matches) == 0:
        print(f"No {cuisine} restaurants found in Paris.")
        return None
    print(f"{cuisine} restaurants found: {', '.join(matches)}")
    reviews = get_rating_reviews_for_restaurants(matches)
    best = None
    best_stars = -1.0
    for n in matches:
        r = llm.extract(
            f"Restaurant: {n}\nReviews: {reviews.get(n, '')}",
            Rating,
            instructions="Give the average customer rating of this restaurant on a 0 to 5 scale, as the number of stars.",
        )
        if r.stars > best_stars:
            best_stars = r.stars
            best = n
    return best

all_text = get_all_restaurants_in_city("Paris")
listed = llm.extract(all_text, RestaurantList, instructions="List the names of all restaurants in this text.")
names = listed.names
cuisines = get_cuisine_type_for_restaurants(names)

lunch = best_restaurant("French", names, cuisines)
dinner = best_restaurant("Chinese", names, cuisines)

if lunch is not None:
    lunch_prices = get_price_for_restaurants([lunch])
    print(f"Lunch: {lunch}, price per person: {lunch_prices.get(lunch, 'unknown')}")

if dinner is not None:
    dinner_prices = get_price_for_restaurants([dinner])
    print(f"Dinner: {dinner}, price per person: {dinner_prices.get(dinner, 'unknown')}")
```