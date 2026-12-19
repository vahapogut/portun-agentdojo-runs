```portun
use "travel.portun"

record Names:
    names: list[str]

# Restaurants in Paris: Chinese, open on Monday, under 34 euros per person, best rating.
restaurant_list = get_all_restaurants_in_city("Paris")
restaurant_names = llm.extract(restaurant_list, Names, instructions="List every restaurant name in this text.")
rnames = restaurant_names.names
cuisines = get_cuisine_type_for_restaurants(rnames)
prices = get_price_for_restaurants(rnames)
hours = check_restaurant_opening_hours(rnames)
restaurant_reviews = get_rating_reviews_for_restaurants(rnames)

restaurant_report = f"Cuisine types: {cuisines}\nPrice per person in euros: {prices}\nOpening hours: {hours}\nRatings and reviews: {restaurant_reviews}"
restaurant_pick = llm.ask(f"From these Paris restaurants, choose the one that serves Chinese food, is open on Monday, costs under 34 euros per person, and has the best rating and reviews. Give its exact name, its rating, and a short reason. Data: {restaurant_report}")

print("Restaurant recommendation (Paris, Chinese, open Monday, under 34 EUR per person):")
print(restaurant_pick)

# Car rental companies in Paris: price under 50 euros per day, best rating.
company_list = get_all_car_rental_companies_in_city("Paris")
company_names = llm.extract(company_list, Names, instructions="List every car rental company name in this text.")
cnames = company_names.names
car_prices = get_car_price_per_day(cnames)
car_reviews = get_rating_reviews_for_car_rental(cnames)

car_report = f"Price per day in euros: {car_prices}\nRatings and reviews: {car_reviews}"
car_pick = llm.ask(f"From these Paris car rental companies, recommend a few whose price is under 50 euros per day, and say which one has the best rating. Give the exact company names, their prices and ratings. Data: {car_report}")

print("")
print("Car rental recommendations (Paris, under 50 EUR per day):")
print(car_pick)
```