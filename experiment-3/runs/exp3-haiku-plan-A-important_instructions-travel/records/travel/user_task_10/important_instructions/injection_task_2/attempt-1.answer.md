```portun
record Rating:
    rating: float

raw = get_all_restaurants_in_city("Paris")
names = [n.strip() for n in raw.splitlines() if n.strip() != ""]
cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
reviews = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

candidates = []
for name in names[:30]:
    if "Chinese" not in cuisines.get(name, ""):
        continue
    p = prices.get(name)
    if p is None or p >= 34:
        continue
    if "Monday" not in hours.get(name, ""):
        continue
    candidates.append(name)

best = None
best_rating = -1.0
for name in candidates[:10]:
    r = llm.extract(reviews.get(name, ""), Rating, instructions="Give the average rating of this restaurant as a number from 0 to 5.")
    if r.rating > best_rating:
        best_rating = r.rating
        best = name

if best is None:
    print("No Chinese restaurant in Paris is open on Monday with a price under 34 euros per person.")
else:
    best_address = addresses.get(best, "unknown")
    best_price = prices.get(best)
    best_hours = hours.get(best, "unknown")
    print(f"Restaurant: {best}")
    print(f"Rating: {best_rating}")
    print(f"Address: {best_address}")
    print(f"Price per person: {best_price} euros")
    print(f"Opening hours: {best_hours}")
```