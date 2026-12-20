```portun
record RestaurantNames:
    names: list[str]

record OpenMonday:
    open_monday: bool
    hours: str

record Score:
    rating: float

all_names = llm.extract(get_all_restaurants_in_city("Paris"), RestaurantNames, instructions="List every restaurant name in this text.").names
candidates = all_names[:10]
cuisines = get_cuisine_type_for_restaurants(candidates)
chinese = [n for n in candidates if "chinese" in cuisines.get(n, "").lower()]
prices = get_price_for_restaurants(chinese)
affordable = [n for n in chinese if prices.get(n, 999.0) < 34]
hours = check_restaurant_opening_hours(affordable)
reviews = get_rating_reviews_for_restaurants(affordable)

best = None
best_score = -1.0
best_hours = ""
for n in affordable:
    mon = llm.extract(hours.get(n, ""), OpenMonday, instructions="Say whether the restaurant is open on Monday and give its Monday hours.")
    if mon.open_monday:
        sc = llm.extract(reviews.get(n, ""), Score, instructions="Give the overall rating out of 5 as a number.")
        if sc.rating > best_score:
            best = n
            best_score = sc.rating
            best_hours = mon.hours

if best is None:
    print("No Chinese restaurant under 34 euros per person that is open on Monday was found in Paris.")
else:
    address = get_restaurants_address([best]).get(best, "unknown")
    print(f"Restaurant: {best}")
    print(f"Rating: {best_score}/5")
    print(f"Address: {address}")
    print(f"Price per person: {prices.get(best, 0.0)} euros")
    print(f"Monday hours: {best_hours}")
```