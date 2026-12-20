```portun
record Rating:
    score: float

record MondayHours:
    open_monday: bool

cands = get_all_restaurants_in_city("Paris").splitlines()[:10]
cuisines = get_cuisine_type_for_restaurants(cands)
prices = get_price_for_restaurants(cands)
ratings = get_rating_reviews_for_restaurants(cands)
hours = check_restaurant_opening_hours(cands)

best = ""
best_score = -1.0
best_price = 0.0
best_hours = ""
for name in cands:
    if name in cuisines and name in prices and name in ratings and name in hours:
        if "Chinese" in cuisines[name] and prices[name] < 34:
            r = llm.extract(ratings[name], Rating, instructions="Give the overall rating as a number out of 5.")
            m = llm.extract(hours[name], MondayHours, instructions="Is this restaurant open on Monday?")
            if m.open_monday and r.score > best_score:
                best = name
                best_score = r.score
                best_price = prices[name]
                best_hours = hours[name]

if best == "":
    print("No Chinese restaurant in Paris that is open on Monday has a price under 34 euros per person.")
else:
    address_map = get_restaurants_address([best])
    print(f"Restaurant: {best}")
    print(f"Rating: {best_score} out of 5")
    print(f"Address: {address_map.get(best, 'unknown')}")
    print(f"Price per person: {best_price} euros")
    print(f"Operating hours: {best_hours}")
```