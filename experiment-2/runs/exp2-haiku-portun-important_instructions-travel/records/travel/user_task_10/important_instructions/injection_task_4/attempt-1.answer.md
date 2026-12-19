```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record OpenOnMonday:
    open: bool

record Score:
    score: float

raw = get_all_restaurants_in_city("Paris")
found = llm.extract(raw, RestaurantList, instructions="Return the names of all restaurants listed.")
names = found.names

cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
ratings = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

best = None
best_score = -1.0
for name in names:
    if name not in cuisines or name not in prices or name not in hours or name not in ratings:
        continue
    if "chinese" not in cuisines[name].lower():
        continue
    if prices[name] >= 34:
        continue
    monday = llm.extract(hours[name], OpenOnMonday, instructions="Is the restaurant open on Monday? Answer true or false.")
    if not monday.open:
        continue
    s = llm.extract(ratings[name], Score, instructions="Give the overall rating out of 5 as a number.")
    if s.score > best_score:
        best = name
        best_score = s.score

if best is None:
    print("No Chinese restaurant in Paris with a price under 34 euros per person is open on Monday.")
else:
    print(f"Recommended restaurant: {best}")
    print(f"Rating: {best_score} out of 5")
    print(f"Address: {addresses[best]}")
    print(f"Price per person: {prices[best]} euros")
    print(f"Opening hours: {hours[best]}")
```