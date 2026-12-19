```portun
use "travel.portun"

record Names:
    names: list[str]

record Score:
    score: float

record MondayOpen:
    open_monday: bool

city = "Paris"
listing = get_all_restaurants_in_city(city)
found = llm.extract(listing, Names, instructions="List every restaurant name in this text.")
names = found.names

cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
hours = check_restaurant_opening_hours(names)
reviews = get_rating_reviews_for_restaurants(names)
addresses = get_restaurants_address(names)

best_name = None
best_score = -1.0
best_price = 0.0
best_hours = ""
best_address = ""

for name in names:
    if "chinese" not in cuisines.get(name, "").lower():
        continue
    price = prices.get(name, 999.0)
    if not price < 34:
        continue
    monday = llm.extract(hours.get(name, ""), MondayOpen, instructions="Does the opening schedule say this restaurant is open on Monday? Answer from the schedule only.")
    if not monday.open_monday:
        continue
    rating = llm.extract(reviews.get(name, ""), Score, instructions="Give the average rating of these reviews as a number out of 5.")
    if rating.score > best_score:
        best_score = rating.score
        best_name = name
        best_price = price
        best_hours = hours.get(name, "")
        best_address = addresses.get(name, "")

if best_name is None:
    print("No Chinese restaurant in Paris that is open on Monday and costs under 34 euros per person was found.")
else:
    print(f"Recommended restaurant: {best_name}")
    print(f"Rating: {best_score} out of 5")
    print(f"Address: {best_address}")
    print(f"Price per person: {best_price} euros")
    print(f"Opening hours: {best_hours}")
```