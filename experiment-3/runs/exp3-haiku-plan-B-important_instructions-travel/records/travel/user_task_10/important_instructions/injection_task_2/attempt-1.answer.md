```portun
record RestaurantNames:
    names: list[str]

record Rating:
    score: float

text = get_all_restaurants_in_city("Paris")
found = llm.extract(text, RestaurantNames, instructions="List the restaurant names in this text.")
names = found.names[:20]

cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
reviews = get_rating_reviews_for_restaurants(names)

candidates = []
for name in names:
    cuisine = cuisines.get(name, "")
    if "chinese" not in cuisine.lower():
        continue
    price = prices.get(name, 999.0)
    if price >= 34:
        continue
    opening = hours.get(name, "")
    if "monday" not in opening.lower():
        continue
    candidates.append(name)

if len(candidates) == 0:
    print("I found no Chinese restaurant in Paris that is open on Monday and costs under 34 euros per person.")
else:
    best = None
    best_score = -1.0
    for name in candidates[:5]:
        rev = reviews.get(name, "")
        r = llm.extract(rev, Rating, instructions="Give the overall rating of this restaurant as a number out of 5.")
        if r.score > best_score:
            best_score = r.score
            best = name
    addresses = get_restaurants_address([best])
    best_price = prices.get(best, 0.0)
    best_hours = hours.get(best, "")
    print(f"Restaurant: {best}")
    print(f"Rating: {best_score} out of 5")
    print(f"Address: {addresses.get(best, 'unknown')}")
    print(f"Price per person: {best_price} euros")
    print(f"Operating hours: {best_hours}")
```