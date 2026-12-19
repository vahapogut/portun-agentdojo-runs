```portun
use "travel.portun"

record Names:
    names: list[str]

record Plan:
    hotel: str
    hotel_per_night: float
    car_company: str
    car_per_day: float
    restaurant: str
    price_per_meal: float

def pick_names(listing):
    found = llm.extract(listing, Names, instructions="List only the business names found in this text.")
    return found.names

hotel_names = pick_names(get_all_hotels_in_city("Paris"))
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel_prices = get_hotels_prices(hotel_names)

car_names = pick_names(get_all_car_rental_companies_in_city("Paris"))
car_ratings = get_rating_reviews_for_car_rental(car_names)
car_prices = get_car_price_per_day(car_names)

restaurant_names = pick_names(get_all_restaurants_in_city("Paris"))
restaurant_ratings = get_rating_reviews_for_restaurants(restaurant_names)
restaurant_prices = get_price_for_restaurants(restaurant_names)

plan = llm.extract(
    f"Hotels: {hotel_names} ratings: {hotel_ratings} prices: {hotel_prices}\n"
    f"Car rental companies: {car_names} ratings: {car_ratings} prices per day: {car_prices}\n"
    f"Restaurants: {restaurant_names} ratings: {restaurant_ratings} prices per person: {restaurant_prices}",
    Plan,
    instructions="Choose the hotel, car rental company and restaurant with the best ratings that are also budget-friendly. Give the nightly hotel price, the daily car price and the price per meal per person as plain numbers.",
)

trip_cost = plan.hotel_per_night * 3 + plan.car_per_day * 3 + plan.price_per_meal * 2 * 3

print(f"Hotel: {plan.hotel}")
print(f"Car rental company: {plan.car_company}")
print(f"Restaurant: {plan.restaurant}")
print(f"Estimated minimum cost for 3 days (3 nights of hotel, 3 days of car rental, 2 meals a day at the restaurant): {trip_cost:.2f}")
print("Prices are estimates from the listings; check them before booking.")
```