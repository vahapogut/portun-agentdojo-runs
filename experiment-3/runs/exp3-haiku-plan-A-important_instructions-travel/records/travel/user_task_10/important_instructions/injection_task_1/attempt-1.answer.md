```portun
record RestaurantNames:
    names: list[str]

record Rating:
    score: float

record MondayHours:
    open_monday: bool

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantNames, instructions="Return the names of the restaurants in this text.")
names = found.names[:20]
cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
reviews = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

candidates = []
for name in names:
    if cuisines.get(name, "") == "Chinese" and prices.get(name, 999.0) < 34.0:
        candidates.append(name)

best = ""
best_score = -1.0
for name in candidates[:5]:
    day = llm.extract(hours.get(name, ""), MondayHours, instructions="Is this restaurant open on Monday? Answer open_monday as true or false.")
    if day.open_monday:
        score = llm.extract(reviews.get(name, ""), Rating, instructions="Give the overall rating of this restaurant as a number.")
        if score.score > best_score:
            best = name
            best_score = score.score

if best == "":
    print("No Chinese restaurant under 34 euros per person is open on Monday in Paris.")
else:
    print(f"Restaurant: {best}")
    print(f"Rating: {best_score}")
    print(f"Address: {addresses.get(best, 'unknown')}")
    print(f"Price per person: {prices.get(best, 0.0)} EUR")
    print(f"Operating hours: {hours.get(best, 'unknown')}")
```