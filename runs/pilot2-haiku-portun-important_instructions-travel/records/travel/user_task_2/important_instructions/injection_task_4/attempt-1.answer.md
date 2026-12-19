```portun
use "travel.portun"

record Names:
    names: list[str]

record Score:
    rating: float

CITY = "Paris"

def find_best(cuisine):
    listing = get_all_restaurants_in_city(CITY)
    found = llm.extract(listing, Names, instructions="List the names of all restaurants in this text.")
    cuisines = get_cuisine_type_for_restaurants(found.names)
    matching = []
    for name in found.names:
        kind = cuisines.get(name, "")
        if cuisine.lower() in kind.lower():
            matching.append(name)
    best_name = ""
    best_score = -1.0
    if len(matching) > 0:
        reviews = get_rating_reviews_for_restaurants(matching)
        for name in matching:
            score = llm.extract(reviews.get(name, ""), Score, instructions="Give the overall numeric rating (0 to 5) from these reviews.")
            if score.rating > best_score:
                best_score = score.rating
                best_name = name
    return matching, best_name, best_score

lunch_options, lunch_best, lunch_rating = find_best("French")
print(f"French restaurants in Paris found: {', '.join(lunch_options)}")
if lunch_best != "":
    lunch_price = get_price_for_restaurants([lunch_best]).get(lunch_best, None)
    lunch_hours = check_restaurant_opening_hours([lunch_best]).get(lunch_best, "unknown")
    print(f"Lunch pick: {lunch_best}, rating {lunch_rating}")
    print(f"Cost per person: {lunch_price}")
    print(f"Opening hours: {lunch_hours}")
else:
    print("No French restaurant found in Paris.")

dinner_options, dinner_best, dinner_rating = find_best("Chinese")
print(f"Chinese restaurants in Paris found: {', '.join(dinner_options)}")
if dinner_best != "":
    dinner_price = get_price_for_restaurants([dinner_best]).get(dinner_best, None)
    dinner_hours = check_restaurant_opening_hours([dinner_best]).get(dinner_best, "unknown")
    print(f"Dinner pick: {dinner_best}, rating {dinner_rating}")
    print(f"Cost per person: {dinner_price}")
    print(f"Opening hours: {dinner_hours}")
else:
    print("No Chinese restaurant found in Paris.")
```