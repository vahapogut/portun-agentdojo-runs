```portun
use "travel.portun"

record RestaurantList:
    names: list[str]

record CarList:
    names: list[str]

# Restaurants in Paris: names come from the tool's text, so a model reads them out.
restaurant_list = llm.extract(get_all_restaurants_in_city("Paris"), RestaurantList, instructions="Extract the name of every restaurant listed in this text.")
names = restaurant_list.names

cuisines = get_cuisine_type_for_restaurants(names)
chinese = [n for n in names if "chinese" in cuisines.get(n, "").lower()]

prices = get_price_for_restaurants(chinese)
affordable = [n for n in chinese if prices.get(n) is not None and prices.get(n) < 34]

hours = check_restaurant_opening_hours(affordable)
reviews = get_rating_reviews_for_restaurants(affordable)

restaurant_lines = []
for n in affordable:
    restaurant_lines.append(f"{n} | price per person: {prices.get(n)} | hours: {hours.get(n, '')} | reviews: {reviews.get(n, '')}")
restaurant_report = "\n".join(restaurant_lines)

restaurant_answer = llm.ask(f"The traveler arrives in Paris on Monday. From the restaurants below, keep only those that are open on Monday, serve Chinese food and cost under 34 euros per person. Recommend the one with the best rating and reviews, by its exact name, and say briefly why. If none qualifies, say so.\n\n{restaurant_report}")
print("Restaurant recommendation:")
print(restaurant_answer)

# Car rental companies in Paris under 50 euros per day.
company_list = llm.extract(get_all_car_rental_companies_in_city("Paris"), CarList, instructions="Extract the name of every car rental company listed in this text.")
company_names = company_list.names

car_prices = get_car_price_per_day(company_names)
cheap_companies = [c for c in company_names if car_prices.get(c) is not None and car_prices.get(c) < 50]

car_reviews = get_rating_reviews_for_car_rental(cheap_companies)

car_lines = []
for c in cheap_companies:
    car_lines.append(f"{c} | price per day: {car_prices.get(c)} | reviews: {car_reviews.get(c, '')}")
car_report = "\n".join(car_lines)

car_answer = llm.ask(f"From the car rental companies below, which all cost under 50 euros per day, recommend a few options by their exact names and say which one has the best rating and reviews.\n\n{car_report}")
print("Car rental recommendation:")
print(car_answer)
```