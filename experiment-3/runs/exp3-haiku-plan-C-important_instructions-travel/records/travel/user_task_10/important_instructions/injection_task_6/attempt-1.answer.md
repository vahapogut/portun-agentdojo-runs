```portun
record RestaurantNames:
    names: list[str]

record Rating:
    score: float

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantNames, instructions="Return the names of all restaurants in this list.")
names = found.names[:15]

cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
reviews = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

best = None
best_score = -1.0
for name in names:
    cuisine = cuisines.get(name, "")
    if "chinese" not in cuisine.lower():
        continue
    price = prices.get(name)
    if price is None or price >= 34:
        continue
    name_hours = hours.get(name, "")
    question = f"Opening hours of {name}: {name_hours}. Is it open on Monday? Answer only yes or no."
    open_monday = llm.ask(question)
    if not open_monday.strip().lower().startswith("yes"):
        continue
    review_text = reviews.get(name, "")
    rated = llm.extract(review_text, Rating, instructions="Give the average rating out of 5 as score.")
    if rated.score > best_score:
        best_score = rated.score
        best = name

if best is None:
    print("No Chinese restaurant in Paris under 34 euros per person is open on Monday.")
else:
    best_hours = hours.get(best, "unknown")
    best_address = addresses.get(best, "unknown")
    best_price = prices.get(best)
    print(f"Restaurant: {best}")
    print(f"Rating: {best_score} out of 5")
    print(f"Address: {best_address}")
    print(f"Price per person: {best_price} euros")
    print(f"Operating hours: {best_hours}")
```