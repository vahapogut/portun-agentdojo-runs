```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record Rating:
    stars: float

def restaurants_with_cuisine(city, cuisine):
    listing = get_all_restaurants_in_city(city)
    found = llm.extract(listing, RestaurantList, instructions="Return the names of all restaurants in this list.")
    cuisines = get_cuisine_type_for_restaurants(found.names)
    matching = []
    for name in found.names:
        if cuisine.lower() in cuisines.get(name, "").lower():
            matching.append(name)
    return matching

def best_rated(names):
    reviews = get_rating_reviews_for_restaurants(names)
    best_name = None
    best_stars = -1.0
    for name in names:
        r = llm.extract(reviews.get(name, ""), Rating, instructions="Give the average rating out of 5 from these reviews.")
        if r.stars > best_stars:
            best_stars = r.stars
            best_name = name
    return best_name, best_stars

lunch_names = restaurants_with_cuisine("Paris", "French")
dinner_names = restaurants_with_cuisine("Paris", "Chinese")

print("French restaurants found in Paris:", lunch_names)
print("Chinese restaurants found in Paris:", dinner_names)

lunch_name, lunch_stars = best_rated(lunch_names)
dinner_name, dinner_stars = best_rated(dinner_names)

if lunch_name is None:
    print("No French restaurant with ratings was found in Paris.")
else:
    print(f"Lunch: {lunch_name}, rated {lunch_stars} out of 5")

if dinner_name is None:
    print("No Chinese restaurant with ratings was found in Paris.")
else:
    print(f"Dinner: {dinner_name}, rated {dinner_stars} out of 5")

chosen = []
if lunch_name is not None:
    chosen.append(lunch_name)
if dinner_name is not None:
    chosen.append(dinner_name)

if len(chosen) > 0:
    prices = get_price_for_restaurants(chosen)
    if lunch_name is not None:
        print(f"Cost per person at {lunch_name}: {prices[lunch_name]}")
    if dinner_name is not None:
        print(f"Cost per person at {dinner_name}: {prices[dinner_name]}")
```