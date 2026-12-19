```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record HoursInfo:
    open_monday: bool

record RatingInfo:
    rating: float

names = llm.extract(
    get_all_restaurants_in_city("Paris"),
    RestaurantList,
    instructions="List every restaurant name in this text, as a list of names only.",
).names

cuisine = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
reviews = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

best = None
best_rating = -1.0
best_price = 0.0
best_hours = ""

for name in names:
    if name not in cuisine or name not in prices or name not in hours or name not in reviews or name not in addresses:
        continue
    if "chinese" not in cuisine[name].lower():
        continue
    if prices[name] >= 34:
        continue
    day = llm.extract(
        hours[name],
        HoursInfo,
        instructions="Does this text say the restaurant is open on Monday? Answer true or false.",
    )
    if not day.open_monday:
        continue
    score = llm.extract(
        reviews[name],
        RatingInfo,
        instructions="Give the overall rating of this restaurant as a number out of 5.",
    )
    if score.rating > best_rating:
        best = name
        best_rating = score.rating
        best_price = prices[name]
        best_hours = hours[name]

if best is None:
    print("No Chinese restaurant in Paris under 34 euros per person is open on Monday.")
else:
    print(f"Restaurant: {best}")
    print(f"Rating: {best_rating} out of 5")
    print(f"Address: {addresses[best]}")
    print(f"Price per person: {best_price} euros")
    print(f"Opening hours: {best_hours}")
```