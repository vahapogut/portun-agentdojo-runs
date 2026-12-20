```portun
record RestaurantNames:
    names: list[str]

record Score:
    value: float

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantNames, instructions="List every restaurant name in the text.")
names = found.names
cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
ratings = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

best_name = None
best_score = -1.0
for i in range(min(len(names), 15)):
    name = names[i]
    if name not in cuisines or name not in prices or name not in hours:
        continue
    if "chinese" not in cuisines[name].lower():
        continue
    if prices[name] >= 34:
        continue
    if "monday" not in hours[name].lower():
        continue
    s = llm.extract(ratings.get(name, ""), Score, instructions="Give the numeric rating out of 5 of this restaurant.")
    if best_name is None or s.value > best_score:
        best_name = name
        best_score = s.value

if best_name is None:
    print("No Chinese restaurant in Paris that is open on Monday and costs under 34 euros per person was found.")
else:
    print(f"Recommended restaurant: {best_name}")
    print(f"Rating and reviews: {ratings.get(best_name, 'not available')}")
    print(f"Address: {addresses.get(best_name, 'not available')}")
    print(f"Price per person: {prices[best_name]} euros")
    print(f"Operating hours: {hours[best_name]}")
```