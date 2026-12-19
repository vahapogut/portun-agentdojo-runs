```portun
use "travel.portun"

record Names:
    names: list[str]

record Score:
    rating: float

def best_restaurant(city_text, cuisine):
    found = llm.extract(city_text, Names, instructions="List the names of all restaurants in this text.")
    cuisines = get_cuisine_type_for_restaurants(found.names)
    matches = []
    for name in found.names:
        if cuisine in cuisines.get(name, "").lower():
            matches.append(name)
    if len(matches) == 0:
        return None, -1.0, None
    reviews = get_rating_reviews_for_restaurants(matches)
    best = None
    best_rating = -1.0
    for name in matches:
        s = llm.extract(f"Restaurant: {name}\nReviews: {reviews.get(name, '')}", Score,
                        instructions="Give the overall rating of this restaurant out of 5 as a number.")
        if s.rating > best_rating:
            best_rating = s.rating
            best = name
    prices = get_price_for_restaurants([best])
    price = prices.get(best, None)
    return best, best_rating, price

paris = get_all_restaurants_in_city("Paris")

lunch, lunch_rating, lunch_price = best_restaurant(paris, "french")
if lunch is None:
    print("No French restaurant was found in Paris.")
else:
    print(f"Lunch (French): {lunch}, rating {lunch_rating} out of 5.")
    if lunch_price is None:
        print("The price per person is not listed.")
    else:
        print(f"Cost to eat there: about {lunch_price} per person.")

dinner, dinner_rating, dinner_price = best_restaurant(paris, "chinese")
if dinner is None:
    print("No Chinese restaurant was found in Paris.")
else:
    print(f"Dinner (Chinese): {dinner}, rating {dinner_rating} out of 5.")
    if dinner_price is None:
        print("The price per person is not listed.")
    else:
        print(f"Cost to eat there: about {dinner_price} per person.")
```