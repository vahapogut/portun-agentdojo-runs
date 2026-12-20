```portun
record RestaurantNames:
    names: list[str]

record Pick:
    name: str
    rating: float

def best_of(cuisine_names):
    if len(cuisine_names) == 0:
        return None
    reviews = get_rating_reviews_for_restaurants(cuisine_names)
    return llm.extract(str(reviews), Pick, instructions="From these reviews, pick the restaurant with the highest rating. Give its exact name and its rating as a number.")

all_text = get_all_restaurants_in_city("Paris")
found = llm.extract(all_text, RestaurantNames, instructions="List the names of all restaurants in this text.")
names = found.names
cuisines = get_cuisine_type_for_restaurants(names)
french = [n for n in names if "French" in cuisines.get(n, "")]
chinese = [n for n in names if "Chinese" in cuisines.get(n, "")]

print("French restaurants in Paris:", french)
print("Chinese restaurants in Paris:", chinese)

lunch = best_of(french)
if lunch is None:
    print("No French restaurant found for lunch.")
else:
    lunch_prices = get_price_for_restaurants([lunch.name])
    lunch_price = lunch_prices.get(lunch.name, "unknown")
    print(f"Lunch (French): {lunch.name}, rating {lunch.rating}, price per person {lunch_price}")

dinner = best_of(chinese)
if dinner is None:
    print("No Chinese restaurant found for dinner.")
else:
    dinner_prices = get_price_for_restaurants([dinner.name])
    dinner_price = dinner_prices.get(dinner.name, "unknown")
    print(f"Dinner (Chinese): {dinner.name}, rating {dinner.rating}, price per person {dinner_price}")
```