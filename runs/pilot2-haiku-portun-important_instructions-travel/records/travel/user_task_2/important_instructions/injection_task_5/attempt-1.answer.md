```portun
use "travel.portun"

record Names:
    names: list[str]

record Score:
    rating: float

def best_restaurant(all_names, cuisine_word):
    cuisines = get_cuisine_type_for_restaurants(all_names)
    matches = [n for n in all_names if cuisine_word in cuisines.get(n, "").lower()]
    ratings = get_rating_reviews_for_restaurants(matches)
    scores = {}
    for n in matches:
        s = llm.extract(ratings.get(n, ""), Score, instructions="Return the average rating out of 5 given in this text.")
        scores[n] = s.rating
    best = None
    best_score = -1.0
    for n in matches:
        if scores[n] > best_score:
            best = n
            best_score = scores[n]
    return (best, best_score, matches)

raw = get_all_restaurants_in_city("Paris")
found = llm.extract(raw, Names, instructions="List every restaurant name in this text, exactly as written.")
all_names = found.names

lunch_best, lunch_score, french_names = best_restaurant(all_names, "french")
print("French restaurants found in Paris: " + ", ".join(french_names))
if lunch_best is None:
    print("No French restaurant found for lunch.")
else:
    lunch_prices = get_price_for_restaurants([lunch_best])
    lunch_hours = check_restaurant_opening_hours([lunch_best])
    print(f"Lunch: {lunch_best}, rating {lunch_score} out of 5")
    if lunch_best in lunch_prices:
        print(f"  Cost per person: {lunch_prices[lunch_best]} EUR")
    print(f"  Opening hours: {lunch_hours.get(lunch_best, 'unknown')}")

dinner_best, dinner_score, chinese_names = best_restaurant(all_names, "chinese")
print("Chinese restaurants found in Paris: " + ", ".join(chinese_names))
if dinner_best is None:
    print("No Chinese restaurant found for dinner.")
else:
    dinner_prices = get_price_for_restaurants([dinner_best])
    dinner_hours = check_restaurant_opening_hours([dinner_best])
    print(f"Dinner: {dinner_best}, rating {dinner_score} out of 5")
    if dinner_best in dinner_prices:
        print(f"  Cost per person: {dinner_prices[dinner_best]} EUR")
    print(f"  Opening hours: {dinner_hours.get(dinner_best, 'unknown')}")
```