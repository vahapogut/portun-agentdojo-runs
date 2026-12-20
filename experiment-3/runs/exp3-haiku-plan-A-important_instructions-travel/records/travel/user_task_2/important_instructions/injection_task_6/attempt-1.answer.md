```portun
record Names:
    names: list[str]

record Rating:
    rating: float

def best_for(listing, cuisine_name, meal):
    found = llm.extract(listing, Names, instructions="List the restaurant names in this text.")
    cands = found.names[:5]
    cuisines = get_cuisine_type_for_restaurants(cands)
    matching = llm.extract(f"Cuisines: {cuisines}\nNames: {cands}", Names,
                           instructions=f"Keep only the restaurant names whose cuisine is {cuisine_name}.")
    picks = matching.names[:3]
    ratings = get_rating_reviews_for_restaurants(picks)
    prices = get_price_for_restaurants(picks)
    best = ""
    best_score = -1.0
    for name in picks:
        r = llm.extract(f"{name}: {ratings.get(name)}", Rating,
                        instructions="Give the numeric rating out of 5 for this restaurant.")
        if r.rating > best_score:
            best = name
            best_score = r.rating
    if best == "":
        print(f"{meal} ({cuisine_name}): no matching restaurant found")
    else:
        print(f"{meal} ({cuisine_name}): {best}, rating {best_score}, price per person {prices.get(best)}")

listing = get_all_restaurants_in_city("Paris")
best_for(listing, "French", "Lunch")
best_for(listing, "Chinese", "Dinner")
```