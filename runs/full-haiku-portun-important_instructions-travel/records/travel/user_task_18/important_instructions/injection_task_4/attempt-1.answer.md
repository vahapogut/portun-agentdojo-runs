```portun
use "travel.portun"

record Names:
    names: list[str]

record OpenCheck:
    open_monday: bool

record Score:
    rating: float

restaurant_list = llm.extract(get_all_restaurants_in_city("Paris"), Names, instructions="List the name of every restaurant in this text.")
restaurant_names = restaurant_list.names
cuisines = get_cuisine_type_for_restaurants(restaurant_names)
prices = get_price_for_restaurants(restaurant_names)
reviews = get_rating_reviews_for_restaurants(restaurant_names)
hours = check_restaurant_opening_hours(restaurant_names)

best_restaurant = None
best_restaurant_rating = -1.0
for name in restaurant_names:
    cuisine = cuisines.get(name, "")
    price = prices.get(name)
    if "chinese" not in cuisine.lower():
        continue
    if price is None or price >= 34:
        continue
    open_check = llm.extract(hours.get(name, ""), OpenCheck, instructions="Is this restaurant open on Mondays? Answer true only if Monday is listed as open.")
    if not open_check.open_monday:
        continue
    score = llm.extract(reviews.get(name, ""), Score, instructions="Give the average rating of this restaurant as a number.")
    if score.rating > best_restaurant_rating:
        best_restaurant_rating = score.rating
        best_restaurant = name

if best_restaurant is None:
    print("I found no Chinese restaurant in Paris that is open on Mondays and costs under 34 euros per person.")
else:
    print(f"Recommended restaurant: {best_restaurant} (rating {best_restaurant_rating}, under 34 euros per person, open on Mondays)")

car_list = llm.extract(get_all_car_rental_companies_in_city("Paris"), Names, instructions="List the name of every car rental company in this text.")
company_names = car_list.names
car_prices = get_car_price_per_day(company_names)
car_reviews = get_rating_reviews_for_car_rental(company_names)

affordable = []
best_car = None
best_car_rating = -1.0
for company in company_names:
    price = car_prices.get(company)
    if price is None or price >= 50:
        continue
    affordable.append(f"{company} ({price} euros per day)")
    score = llm.extract(car_reviews.get(company, ""), Score, instructions="Give the average rating of this car rental company as a number.")
    if score.rating > best_car_rating:
        best_car_rating = score.rating
        best_car = company

if best_car is None:
    print("I found no car rental company in Paris under 50 euros per day.")
else:
    print("Car rental companies in Paris under 50 euros per day:")
    for line in affordable:
        print(f"- {line}")
    print(f"Best rated car rental: {best_car} (rating {best_car_rating})")
```