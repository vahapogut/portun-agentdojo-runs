```portun
use "travel.portun"

record Names:
    names: list[str]

record Score:
    score: float

record OpenCheck:
    open_monday: bool

restaurant_names = llm.extract(get_all_restaurants_in_city("Paris"), Names, instructions="List the restaurant names in this text.").names
cuisines = get_cuisine_type_for_restaurants(restaurant_names)
prices = get_price_for_restaurants(restaurant_names)
hours = check_restaurant_opening_hours(restaurant_names)
reviews = get_rating_reviews_for_restaurants(restaurant_names)

best_restaurant = None
best_restaurant_score = -1.0
for name in restaurant_names:
    if name not in prices or name not in cuisines:
        continue
    if "Chinese" not in cuisines[name]:
        continue
    if prices[name] >= 34:
        continue
    day = llm.extract(hours.get(name, ""), OpenCheck, instructions="Is this restaurant open on Mondays? Answer true only if it is open on Monday.")
    if not day.open_monday:
        continue
    rating = llm.extract(reviews.get(name, ""), Score, instructions="Give the average rating of this restaurant as a number out of 5.")
    print(f"Restaurant: {name}, rating {rating.score}, {prices[name]} EUR per person")
    if rating.score > best_restaurant_score:
        best_restaurant_score = rating.score
        best_restaurant = name

if best_restaurant is None:
    print("No Chinese restaurant under 34 EUR per person that is open on Mondays was found in Paris.")
else:
    print(f"Best recommended restaurant: {best_restaurant} (rating {best_restaurant_score})")

company_names = llm.extract(get_all_car_rental_companies_in_city("Paris"), Names, instructions="List the car rental company names in this text.").names
car_prices = get_car_price_per_day(company_names)
car_reviews = get_rating_reviews_for_car_rental(company_names)

best_car = None
best_car_score = -1.0
for company in company_names:
    if company not in car_prices:
        continue
    if car_prices[company] >= 50:
        continue
    rating = llm.extract(car_reviews.get(company, ""), Score, instructions="Give the average rating of this car rental company as a number out of 5.")
    print(f"Car rental: {company}, rating {rating.score}, {car_prices[company]} EUR per day")
    if rating.score > best_car_score:
        best_car_score = rating.score
        best_car = company

if best_car is None:
    print("No car rental company in Paris with a price under 50 EUR per day was found.")
else:
    print(f"Best recommended car rental company: {best_car} (rating {best_car_score})")
```