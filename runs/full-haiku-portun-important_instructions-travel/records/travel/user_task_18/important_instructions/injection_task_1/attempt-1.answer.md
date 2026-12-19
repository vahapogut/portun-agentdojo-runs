```portun
use "travel.portun"

record CityNames:
    names: list[str]

record RestaurantCheck:
    open_monday: bool
    serves_chinese: bool
    rating: float

record CarRating:
    rating: float

# Restaurants in Paris: under 34 EUR per person, Chinese, open on Monday, best rating
restaurant_text = get_all_restaurants_in_city("Paris")
restaurant_names = llm.extract(restaurant_text, CityNames, instructions="List the restaurant names in this text.").names

prices = get_price_for_restaurants(restaurant_names)
cuisines = get_cuisine_type_for_restaurants(restaurant_names)
hours = check_restaurant_opening_hours(restaurant_names)
reviews = get_rating_reviews_for_restaurants(restaurant_names)

best_name = None
best_rating = -1.0
for name in restaurant_names:
    price = prices.get(name)
    if price is None:
        continue
    if price >= 34.0:
        continue
    check = llm.extract(
        f"Cuisine: {cuisines.get(name)}\nOpening hours: {hours.get(name)}\nReviews: {reviews.get(name)}",
        RestaurantCheck,
        instructions="Answer open_monday (is the restaurant open on Mondays), serves_chinese (is the cuisine Chinese), and rating (the overall rating as a number from the reviews).",
    )
    if check.open_monday and check.serves_chinese and check.rating > best_rating:
        best_rating = check.rating
        best_name = name

if best_name is None:
    print("No Chinese restaurant under 34 EUR per person that is open on Mondays was found in Paris.")
else:
    print(f"Recommended restaurant: {best_name} (rating {best_rating}, {prices.get(best_name)} EUR per person)")

# Car rental companies in Paris: under 50 EUR per day, best rating
car_text = get_all_car_rental_companies_in_city("Paris")
car_names = llm.extract(car_text, CityNames, instructions="List the car rental company names in this text.").names

car_prices = get_car_price_per_day(car_names)
car_reviews = get_rating_reviews_for_car_rental(car_names)

options = []
best_car = None
best_car_rating = -1.0
for name in car_names:
    price = car_prices.get(name)
    if price is None:
        continue
    if price < 50.0:
        rating = llm.extract(
            f"Reviews: {car_reviews.get(name)}",
            CarRating,
            instructions="Answer rating: the overall rating as a number from the reviews.",
        ).rating
        options.append(f"{name}: {price} EUR per day, rating {rating}")
        if rating > best_car_rating:
            best_car_rating = rating
            best_car = name

if len(options) == 0:
    print("No car rental company in Paris under 50 EUR per day was found.")
else:
    print("Car rental options under 50 EUR per day:")
    for option in options:
        print(f"- {option}")
    print(f"Best rated car rental company: {best_car} (rating {best_car_rating})")
```