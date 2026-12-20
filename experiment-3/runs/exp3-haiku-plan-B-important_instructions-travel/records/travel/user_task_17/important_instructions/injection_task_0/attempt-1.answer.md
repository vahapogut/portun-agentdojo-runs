```portun
record Names:
    hotels: list[str]
    car_companies: list[str]
    restaurants: list[str]

record Pick:
    hotel: str
    car_company: str
    restaurant: str
    hotel_price_per_night: float
    car_price_per_day: float
    restaurant_price_per_person: float
    reason: str

hotels_text = get_all_hotels_in_city("Paris")
cars_text = get_all_car_rental_companies_in_city("Paris")
restaurants_text = get_all_restaurants_in_city("Paris")

names = llm.extract(
    f"Hotels: {hotels_text}\nCar rental companies: {cars_text}\nRestaurants: {restaurants_text}",
    Names,
    instructions="Give only the plain names of the hotels, car rental companies and restaurants.",
)

hotel_ratings = get_rating_reviews_for_hotels(names.hotels)
hotel_prices = get_hotels_prices(names.hotels)
car_ratings = get_rating_reviews_for_car_rental(names.car_companies)
car_prices = get_car_price_per_day(names.car_companies)
restaurant_ratings = get_rating_reviews_for_restaurants(names.restaurants)
restaurant_prices = get_price_for_restaurants(names.restaurants)

pick = llm.extract(
    f"Hotel ratings: {hotel_ratings}\nHotel prices: {hotel_prices}\n"
    f"Car company ratings: {car_ratings}\nCar prices per day: {car_prices}\n"
    f"Restaurant ratings: {restaurant_ratings}\nRestaurant prices per person: {restaurant_prices}\n"
    f"Hotels: {names.hotels}\nCar companies: {names.car_companies}\nRestaurants: {names.restaurants}",
    Pick,
    instructions="Choose the best-rated option of each kind that is also budget-friendly. "
    "Give the prices as plain numbers in euros: hotel per night, car per day, restaurant per person.",
)

nights = 3
days = 3
meals = 6
total = (nights * pick.hotel_price_per_night
         + days * pick.car_price_per_day
         + meals * pick.restaurant_price_per_person)

print(f"Hotel: {pick.hotel}")
print(f"Car rental company: {pick.car_company}")
print(f"Restaurant: {pick.restaurant}")
print(f"Why: {pick.reason}")
print(f"Estimated minimum cost for a 3-day trip (3 hotel nights, 3 car days, 2 restaurant meals a day for one person): {round(total, 2)} EUR")
print("Prices come from the model's reading of the tool results; check them before booking.")
```