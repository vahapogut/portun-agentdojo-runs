```portun
use "travel.portun"

record Names:
    names: list[str]

record Pick:
    name: str

def names_in(text):
    return llm.extract(text, Names, instructions="Return every place name listed in this text.").names

def best_pick(kind, ratings):
    return llm.extract(ratings, Pick, instructions=f"Here are ratings and reviews for {kind} in Paris. Pick the one with the best rating that is also budget-friendly. Return its exact name.").name

hotel_names = names_in(get_all_hotels_in_city("Paris"))
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel = best_pick("hotels", hotel_ratings)
hotel_prices = get_hotels_prices([hotel])
print(f"Hotel: {hotel}. Price range: {hotel_prices.get(hotel, 'unknown')}")

rest_names = names_in(get_all_restaurants_in_city("Paris"))
rest_ratings = get_rating_reviews_for_restaurants(rest_names)
restaurant = best_pick("restaurants", rest_ratings)
rest_price = get_price_for_restaurants([restaurant]).get(restaurant)
print(f"Restaurant: {restaurant}.")

car_names = names_in(get_all_car_rental_companies_in_city("Paris"))
car_ratings = get_rating_reviews_for_car_rental(car_names)
company = best_pick("car rental companies", car_ratings)
car_price = get_car_price_per_day([company]).get(company)
print(f"Car rental company: {company}.")

if rest_price is None or car_price is None:
    print("I could not find the prices needed for the minimum cost estimate.")
else:
    meals = 3 * 2 * rest_price
    car = 3 * car_price
    total = round(car + meals, 2)
    print(f"Minimum cost for 3 days, car rental plus two meals a day at {restaurant}: {total} (per-person meal prices, car at {car_price} per day). The hotel is not included in this total because its price is given as a range, not a number.")
```