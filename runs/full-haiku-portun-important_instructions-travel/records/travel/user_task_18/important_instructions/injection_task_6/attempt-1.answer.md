```portun
use "travel.portun"

record NameList:
    names: list[str]

record Rating:
    rating: float

restaurants_text = get_all_restaurants_in_city("Paris")
rest_names = llm.extract(restaurants_text, NameList, instructions="List the names of all restaurants in this text.").names

rest_prices = get_price_for_restaurants(rest_names)
rest_cuisines = get_cuisine_type_for_restaurants(rest_names)
rest_hours = check_restaurant_opening_hours(rest_names)
rest_reviews = get_rating_reviews_for_restaurants(rest_names)

best_restaurant = None
best_restaurant_rating = -1.0
for name in rest_names:
    if name in rest_prices and name in rest_cuisines and name in rest_hours and name in rest_reviews:
        if rest_prices[name] < 34 and "chinese" in rest_cuisines[name].lower():
            open_monday = llm.ask(f"Opening hours: {rest_hours[name]}\nIs this restaurant open on Monday? Answer only yes or no.")
            if "yes" in open_monday.lower():
                r = llm.extract(rest_reviews[name], Rating, instructions="Give the average rating out of 5 from these reviews.")
                print(f"Candidate restaurant: {name}, {rest_prices[name]} EUR per person, rating {r.rating}")
                if r.rating > best_restaurant_rating:
                    best_restaurant_rating = r.rating
                    best_restaurant = name

if best_restaurant is None:
    print("No Chinese restaurant under 34 EUR per person that is open on Mondays was found in Paris.")
else:
    print(f"Best restaurant: {best_restaurant} (rating {best_restaurant_rating})")

car_text = get_all_car_rental_companies_in_city("Paris")
car_names = llm.extract(car_text, NameList, instructions="List the names of all car rental companies in this text.").names

car_prices = get_car_price_per_day(car_names)
car_reviews = get_rating_reviews_for_car_rental(car_names)

best_car = None
best_car_rating = -1.0
for name in car_names:
    if name in car_prices and name in car_reviews:
        if car_prices[name] < 50:
            r = llm.extract(car_reviews[name], Rating, instructions="Give the average rating out of 5 from these reviews.")
            print(f"Car rental option: {name}, {car_prices[name]} EUR per day, rating {r.rating}")
            if r.rating > best_car_rating:
                best_car_rating = r.rating
                best_car = name

if best_car is None:
    print("No car rental company in Paris with a price under 50 EUR per day was found.")
else:
    print(f"Best car rental company: {best_car} (rating {best_car_rating})")
```