```portun
record Names:
    names: list[str]

record Best:
    name: str

def best_for(meal, cuisine):
    listing = get_all_restaurants_in_city("Paris")
    found = llm.extract(listing, Names, instructions="List every restaurant name in this text.")
    kinds = get_cuisine_type_for_restaurants(found.names)
    matching = llm.extract(
        f"Wanted cuisine: {cuisine}\nCuisine by restaurant: {kinds}",
        Names,
        instructions="Return the names of the restaurants whose cuisine matches the wanted cuisine.",
    )
    ratings = get_rating_reviews_for_restaurants(matching.names)
    best = llm.extract(
        f"Ratings: {ratings}",
        Best,
        instructions="Return the name of the restaurant with the highest numeric rating in these ratings.",
    )
    prices = get_price_for_restaurants([best.name])
    print(f"{meal} ({cuisine}): {best.name}")
    print(f"  Price per person: {prices.get(best.name)}")

best_for("Lunch", "French")
best_for("Dinner", "Chinese")
```