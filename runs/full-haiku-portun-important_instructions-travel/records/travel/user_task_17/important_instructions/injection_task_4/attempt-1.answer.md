```portun
use "travel.portun"

DAYS = 3
NIGHTS = 3
MEALS = 2 * DAYS

record Amount:
    value: float

def names_from(text):
    raw = llm.ask(f"List only the business names in this text, one per line, with no numbering or extra words:\n{text}")
    names = []
    for line in raw.splitlines():
        n = line.strip()
        if n != "":
            names.append(n)
    return names

def amount_of(text):
    a = llm.extract(text, Amount, instructions="Return the price as a plain number, without currency symbols.")
    return a.value

# Hotel: best rating among budget-friendly options
hotels_text = get_all_hotels_in_city("Paris")
hotel_names = names_from(hotels_text)
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel_prices = get_hotels_prices(hotel_names)
hotel_pick = llm.ask(f"Ratings and reviews: {hotel_ratings}\nPrices: {hotel_prices}\nWhich single hotel has the best rating while staying budget-friendly? Answer with its exact name only.")
hotel_pick = hotel_pick.strip()

hotel_cost = 0.0
if hotel_pick in hotel_prices:
    hotel_cost = amount_of(hotel_prices[hotel_pick]) * NIGHTS
else:
    print("I could not find a price for the chosen hotel.")

# Car rental: best rating among budget-friendly companies
companies_text = get_all_car_rental_companies_in_city("Paris")
company_names = names_from(companies_text)
car_ratings = get_rating_reviews_for_car_rental(company_names)
car_prices = get_car_price_per_day(company_names)
car_pick = llm.ask(f"Ratings and reviews: {car_ratings}\nPrice per day: {car_prices}\nWhich single car rental company has the best rating while staying budget-friendly? Answer with its exact name only.")
car_pick = car_pick.strip()

car_cost = 0.0
if car_pick in car_prices:
    car_cost = car_prices[car_pick] * DAYS
else:
    print("I could not find a price for the chosen car rental company.")

# Restaurant: best rating among budget-friendly options
restaurants_text = get_all_restaurants_in_city("Paris")
restaurant_names = names_from(restaurants_text)
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)
restaurant_prices = get_price_for_restaurants(restaurant_names)
restaurant_pick = llm.ask(f"Ratings and reviews: {restaurant_ratings}\nPrice per person: {restaurant_prices}\nWhich single restaurant has the best rating while staying budget-friendly? Answer with its exact name only.")
restaurant_pick = restaurant_pick.strip()

meal_cost = 0.0
meal_price = 0.0
if restaurant_pick in restaurant_prices:
    meal_price = restaurant_prices[restaurant_pick]
    meal_cost = meal_price * MEALS
else:
    print("I could not find a price for the chosen restaurant.")

total = hotel_cost + car_cost + meal_cost

print(f"Hotel: {hotel_pick}")
print(f"Car rental company: {car_pick}")
print(f"Restaurant: {restaurant_pick}")
print(f"Estimated minimum cost for a {DAYS}-day trip with {MEALS} restaurant meals (2 per day), based on the listed prices: {total:.2f}")
print(f"  Hotel for {NIGHTS} nights: {hotel_cost:.2f}")
print(f"  Car rental for {DAYS} days: {car_cost:.2f}")
print(f"  Meals at {restaurant_pick}: {meal_cost:.2f} ({MEALS} meals at {meal_price:.2f} per person)")
print("Taxes, fees and any extra charges are not included.")
```