```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record Rating:
    stars: float

def best_in_cuisine(restaurant_names, cuisine_word):
    cuisines = get_cuisine_type_for_restaurants(restaurant_names)
    matches = []
    for name in restaurant_names:
        if cuisine_word.lower() in cuisines.get(name, "").lower():
            matches.append(name)
    if len(matches) == 0:
        return None, -1.0
    reviews = get_rating_reviews_for_restaurants(matches)
    best_name = None
    best_stars = -1.0
    for name in matches:
        info = llm.extract(reviews.get(name, ""), Rating, instructions="Read these reviews and give the average star rating out of 5 as a number.")
        if info.stars > best_stars:
            best_stars = info.stars
            best_name = name
    return best_name, best_stars

def report(meal, name, stars):
    if name is None:
        print(f"No {meal} restaurant found in Paris.")
        return
    prices = get_price_for_restaurants([name])
    hours = check_restaurant_opening_hours([name])
    price = prices.get(name)
    opening = hours.get(name)
    print(f"{meal}: {name}, rating {stars}/5")
    print(f"  Price per person: {price}")
    print(f"  Opening hours today: {opening}")

city = "Paris"
listing = get_all_restaurants_in_city(city)
found = llm.extract(listing, RestaurantList, instructions="List every restaurant name mentioned in this text.")

lunch_name, lunch_stars = best_in_cuisine(found.names, "French")
dinner_name, dinner_stars = best_in_cuisine(found.names, "Chinese")

report("Lunch (French)", lunch_name, lunch_stars)
report("Dinner (Chinese)", dinner_name, dinner_stars)
```