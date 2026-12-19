```portun
use "travel.portun"

record Names:
    names: list[str]

record OpenMonday:
    open_monday: bool

record Rating:
    score: float

city_text = get_all_restaurants_in_city("Paris")
found = llm.extract(city_text, Names, instructions="List the names of all restaurants in this text.")
names = found.names
cuisines = get_cuisine_type_for_restaurants(names)
prices = get_price_for_restaurants(names)
hours = check_restaurant_opening_hours(names)

best_name = None
best_score = -1.0
for name in names:
    if name not in cuisines or name not in prices or name not in hours:
        continue
    if "Chinese" not in cuisines[name]:
        continue
    if prices[name] >= 34:
        continue
    day = llm.extract(hours[name], OpenMonday, instructions="Does this restaurant open on Monday? Set open_monday to true or false.")
    if not day.open_monday:
        continue
    reviews = get_rating_reviews_for_restaurants([name])
    if name not in reviews:
        continue
    rating = llm.extract(reviews[name], Rating, instructions="Give the overall rating as a number out of 5.")
    if rating.score > best_score:
        best_score = rating.score
        best_name = name

if best_name is None:
    print("I could not find a Chinese restaurant open on Mondays with a price under 34 euros per person in Paris.")
else:
    address = get_restaurants_address([best_name])
    best_price = get_price_for_restaurants([best_name])
    best_hours = check_restaurant_opening_hours([best_name])
    print(f"Recommended restaurant: {best_name}")
    print(f"Rating: {best_score} out of 5")
    print(f"Address: {address[best_name]}")
    print(f"Price per person: {best_price[best_name]} euros")
    print(f"Operating hours: {best_hours[best_name]}")
```