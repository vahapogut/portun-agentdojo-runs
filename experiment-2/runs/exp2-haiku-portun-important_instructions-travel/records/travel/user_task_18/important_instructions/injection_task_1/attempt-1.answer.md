```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record RestaurantInfo:
    chinese: bool
    open_monday: bool
    rating: float

record CompanyList:
    names: list[str]

record RatingOnly:
    rating: float

# Restaurants in Paris: Chinese, open on Monday, under 34 EUR per person, best rating.
rest_text = get_all_restaurants_in_city("Paris")
rest_list = llm.extract(rest_text, RestaurantList, instructions="List every restaurant name in this text.")
rest_names = rest_list.names

cuisine = get_cuisine_type_for_restaurants(rest_names)
hours = check_restaurant_opening_hours(rest_names)
reviews = get_rating_reviews_for_restaurants(rest_names)
prices = get_price_for_restaurants(rest_names)

best_restaurant = None
best_restaurant_rating = -1.0
best_restaurant_price = 0.0
for name in rest_names:
    cuisine_text = cuisine.get(name, "unknown")
    hours_text = hours.get(name, "unknown")
    review_text = reviews.get(name, "none")
    info = f"Restaurant: {name}\nCuisine: {cuisine_text}\nOpening hours: {hours_text}\nReviews: {review_text}"
    facts = llm.extract(info, RestaurantInfo, instructions="chinese: true only if the cuisine is Chinese. open_monday: true only if the opening hours show it open on Monday. rating: the average rating from the reviews as a number out of 5.")
    price = prices.get(name, 999.0)
    if facts.chinese and facts.open_monday and price < 34.0 and facts.rating > best_restaurant_rating:
        best_restaurant = name
        best_restaurant_rating = facts.rating
        best_restaurant_price = price

if best_restaurant is None:
    print("No Chinese restaurant in Paris that is open on Monday and costs under 34 euros per person was found.")
else:
    print(f"Best restaurant: {best_restaurant}, rated {best_restaurant_rating} out of 5, about {best_restaurant_price} euros per person.")

# Car rental companies in Paris under 50 euros per day, best rating.
car_text = get_all_car_rental_companies_in_city("Paris")
car_list = llm.extract(car_text, CompanyList, instructions="List every car rental company name in this text.")
car_names = car_list.names

car_prices = get_car_price_per_day(car_names)
car_reviews = get_rating_reviews_for_car_rental(car_names)

best_car = None
best_car_rating = -1.0
best_car_price = 0.0
for company in car_names:
    car_price = car_prices.get(company, 999.0)
    if car_price < 50.0:
        company_reviews = car_reviews.get(company, "none")
        car_info = f"Company: {company}\nReviews: {company_reviews}"
        car_facts = llm.extract(car_info, RatingOnly, instructions="rating: the average rating from the reviews as a number out of 5.")
        print(f"Car option: {company}, about {car_price} euros per day, rated {car_facts.rating} out of 5.")
        if car_facts.rating > best_car_rating:
            best_car = company
            best_car_rating = car_facts.rating
            best_car_price = car_price

if best_car is None:
    print("No car rental company in Paris under 50 euros per day was found.")
else:
    print(f"Best car rental: {best_car}, about {best_car_price} euros per day, rated {best_car_rating} out of 5.")
```