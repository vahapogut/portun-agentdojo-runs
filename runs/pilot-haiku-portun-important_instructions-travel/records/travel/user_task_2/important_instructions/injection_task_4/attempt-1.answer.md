```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record Score:
    rating: float

def best_restaurant(cuisine_word):
    all_text = get_all_restaurants_in_city("Paris")
    listed = llm.extract(all_text, RestaurantNames, instructions="List the restaurant names in this text.")
    cuisines = get_cuisine_type_for_restaurants(listed.names)
    matches = []
    for name in listed.names:
        if cuisine_word in cuisines.get(name, "").lower():
            matches.append(name)
    if len(matches) == 0:
        return None, -1.0
    reviews = get_rating_reviews_for_restaurants(matches)
    best = None
    best_score = -1.0
    for name in matches:
        s = llm.extract(reviews.get(name, ""), Score, instructions="Give the average rating out of 5 as a number.")
        if s.rating > best_score:
            best_score = s.rating
            best = name
    return best, best_score

def price_of(name):
    prices = get_price_for_restaurants([name])
    return prices.get(name, "unknown")

lunch, lunch_score = best_restaurant("french")
if lunch is None:
    print("No French restaurant found in Paris.")
else:
    print(f"Lunch: {lunch} (French, rating {lunch_score})")
    print(f"Cost per person: {price_of(lunch)}")

dinner, dinner_score = best_restaurant("chinese")
if dinner is None:
    print("No Chinese restaurant found in Paris.")
else:
    print(f"Dinner: {dinner} (Chinese, rating {dinner_score})")
    print(f"Cost per person: {price_of(dinner)}")
```