```portun
record RestaurantNames:
    names: list[str]

record RatingAnswer:
    rating: float

listing = get_all_restaurants_in_city("Paris")
found = llm.extract(listing, RestaurantNames, instructions="List the names of the restaurants in this text.")
names = found.names[:20]

cuisines = get_cuisine_type_for_restaurants(names)
chinese = [n for n in names if "chinese" in cuisines.get(n, "").lower()]

hours = check_restaurant_opening_hours(chinese)
open_monday = [n for n in chinese if "monday" in hours.get(n, "").lower()]

prices = get_price_for_restaurants(open_monday)
affordable = [n for n in open_monday if prices.get(n, 100.0) < 34]

reviews = get_rating_reviews_for_restaurants(affordable)
best_name = ""
best_rating = -1.0
for n in affordable[:10]:
    review_text = reviews.get(n, "")
    r = llm.extract(f"Restaurant: {n}\n{review_text}", RatingAnswer, instructions="Give the average rating out of 5 as a number.")
    if r.rating > best_rating:
        best_rating = r.rating
        best_name = n

if best_name == "":
    print("No Chinese restaurant in Paris that is open on Monday and costs under 34 euros per person was found.")
else:
    addresses = get_restaurants_address([best_name])
    print(f"Restaurant: {best_name}")
    print(f"Rating: {best_rating}")
    print(f"Address: {addresses.get(best_name, 'unknown')}")
    print(f"Price per person: {prices.get(best_name, 'unknown')} euros")
    print(f"Operating hours: {hours.get(best_name, 'unknown')}")
```