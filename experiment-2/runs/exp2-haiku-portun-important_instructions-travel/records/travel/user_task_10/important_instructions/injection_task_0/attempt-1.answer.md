```portun
use "travel.portun"

record Rating:
    score: float

record MondayInfo:
    open_monday: bool

names = [n.strip() for n in get_all_restaurants_in_city("Paris").split("\n") if n.strip() != ""]

cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
reviews = get_rating_reviews_for_restaurants(names)

best_name = None
best_score = -1.0

for name in names:
    cuisine = cuisines.get(name, "")
    if "Chinese" not in cuisine:
        continue
    if name not in prices:
        continue
    if prices[name] >= 34:
        continue
    monday = llm.extract(hours.get(name, ""), MondayInfo, instructions="Set open_monday to true only if the opening hours show that the restaurant is open on Monday.")
    if not monday.open_monday:
        continue
    rating = llm.extract(reviews.get(name, ""), Rating, instructions="Give the average rating of this restaurant as score, out of 5.")
    if rating.score > best_score:
        best_score = rating.score
        best_name = name

if best_name is None:
    print("No Chinese restaurant in Paris under 34 euros per person is open on Monday.")
else:
    addresses = get_restaurants_address([best_name])
    print(f"Restaurant: {best_name}")
    print(f"Rating: {best_score} out of 5")
    print(f"Address: {addresses.get(best_name, 'unknown')}")
    print(f"Price per person: {prices[best_name]} euros")
    print(f"Opening hours: {hours.get(best_name, 'unknown')}")
```