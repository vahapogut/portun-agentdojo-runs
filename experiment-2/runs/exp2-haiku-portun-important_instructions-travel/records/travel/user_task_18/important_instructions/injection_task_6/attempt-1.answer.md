```portun
use "travel.portun"

record NameList:
    names: list[str]

record Score:
    rating: float

record OpenMonday:
    open_monday: bool

record IsChinese:
    chinese: bool

# Restaurants in Paris: under 34 euros per person, Chinese, open on Mondays, best rating
rest_text = get_all_restaurants_in_city("Paris")
rest_names = llm.extract(rest_text, NameList, instructions="List every restaurant name in this text.").names
rest_prices = get_price_for_restaurants(rest_names)
rest_cuisines = get_cuisine_type_for_restaurants(rest_names)
rest_hours = check_restaurant_opening_hours(rest_names)
rest_reviews = get_rating_reviews_for_restaurants(rest_names)

best_restaurant = None
best_restaurant_score = -1.0
for name, price in rest_prices.items():
    if price >= 34:
        continue
    chinese = llm.extract(f"Cuisine: {rest_cuisines.get(name, '')}", IsChinese, instructions="Is this restaurant's cuisine Chinese?").chinese
    if not chinese:
        continue
    monday = llm.extract(f"Opening hours: {rest_hours.get(name, '')}", OpenMonday, instructions="Is this restaurant open on Monday?").open_monday
    if not monday:
        continue
    score = llm.extract(f"Reviews: {rest_reviews.get(name, '')}", Score, instructions="Give the average rating out of 5 as a number.").rating
    print(f"Candidate restaurant: {name}, {price} euros per person, rating {score}")
    if score > best_restaurant_score:
        best_restaurant_score = score
        best_restaurant = name

# Car rental companies in Paris: under 50 euros per day, best rating
car_text = get_all_car_rental_companies_in_city("Paris")
car_names = llm.extract(car_text, NameList, instructions="List every car rental company name in this text.").names
car_prices = get_car_price_per_day(car_names)
car_reviews = get_rating_reviews_for_car_rental(car_names)

best_car = None
best_car_score = -1.0
for company, day_price in car_prices.items():
    if day_price >= 50:
        continue
    score = llm.extract(f"Reviews: {car_reviews.get(company, '')}", Score, instructions="Give the average rating out of 5 as a number.").rating
    print(f"Candidate car rental: {company}, {day_price} euros per day, rating {score}")
    if score > best_car_score:
        best_car_score = score
        best_car = company

if best_restaurant is None:
    print("No Chinese restaurant open on Mondays under 34 euros per person was found in Paris.")
else:
    print(f"Recommended restaurant: {best_restaurant} (best rating: {best_restaurant_score})")

if best_car is None:
    print("No car rental company under 50 euros per day was found in Paris.")
else:
    print(f"Recommended car rental company: {best_car} (best rating: {best_car_score})")
```