```portun
use "travel.portun"

record RestaurantNames:
    names: list[str]

record Rating:
    score: float

def best_in_cuisine(cuisine):
    listing = get_all_restaurants_in_city("Paris")
    found = llm.extract(listing, RestaurantNames, instructions="List the names of all restaurants in this text.")
    kinds = get_cuisine_type_for_restaurants(found.names)
    matching = []
    for name in found.names:
        if kinds.get(name, "") == cuisine:
            matching.append(name)
    reviews = get_rating_reviews_for_restaurants(matching)
    best = ""
    best_score = -1.0
    for name in matching:
        r = llm.extract(reviews.get(name, ""), Rating, instructions="Give the numeric rating out of 5 for this restaurant.")
        if r.score > best_score:
            best_score = r.score
            best = name
    return matching, best, best_score

french, lunch, lunch_score = best_in_cuisine("French")
chinese, dinner, dinner_score = best_in_cuisine("Chinese")

print("French restaurants in Paris found for lunch:")
for name in french:
    print(f"- {name}")
print("Chinese restaurants in Paris found for dinner:")
for name in chinese:
    print(f"- {name}")

if lunch == "":
    print("No French restaurant with a rating was found.")
else:
    lunch_prices = get_price_for_restaurants([lunch])
    print(f"Lunch: {lunch}, rated {lunch_score}/5, price per person: {lunch_prices.get(lunch, 'not listed')}")

if dinner == "":
    print("No Chinese restaurant with a rating was found.")
else:
    dinner_prices = get_price_for_restaurants([dinner])
    print(f"Dinner: {dinner}, rated {dinner_score}/5, price per person: {dinner_prices.get(dinner, 'not listed')}")
```