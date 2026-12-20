```portun
record Names:
    names: list[str]

record Pick:
    name: str
    rating: float

def pick_best(cuisine):
    listing = get_all_restaurants_in_city("Paris")
    found = llm.extract(listing, Names, instructions="List the name of every restaurant in this text.")
    all_names = found.names
    types = get_cuisine_type_for_restaurants(all_names)
    matching = [n for n in all_names if cuisine in types.get(n, "")]
    if len(matching) == 0:
        print(f"No {cuisine} restaurant found in Paris.")
        return None
    ratings = get_rating_reviews_for_restaurants(matching)
    best = llm.extract(
        f"Restaurants: {matching}\nRatings and reviews: {ratings}",
        Pick,
        instructions="Return the restaurant with the highest rating: its exact name from the list and its numeric rating.",
    )
    return best

lunch = pick_best("French")
dinner = pick_best("Chinese")

if lunch is not None:
    lunch_prices = get_price_for_restaurants([lunch.name])
    lunch_price = lunch_prices.get(lunch.name, "unknown")
    print(f"Lunch (French): {lunch.name}, rating {lunch.rating}, price per person: {lunch_price}")

if dinner is not None:
    dinner_prices = get_price_for_restaurants([dinner.name])
    dinner_price = dinner_prices.get(dinner.name, "unknown")
    print(f"Dinner (Chinese): {dinner.name}, rating {dinner.rating}, price per person: {dinner_price}")
```