```portun
use "travel.portun"

record Names:
    names: list[str]

record Pick:
    name: str

record Amount:
    amount: float

city = "Paris"

# Hotels: best-rated budget option, then its nightly price
hotel_list = llm.extract(get_all_hotels_in_city(city), Names, instructions="List every hotel name in the text.")
hotel_names = hotel_list.names
hotel_ratings = get_rating_reviews_for_hotels(hotel_names)
hotel_prices = get_hotels_prices(hotel_names)
hotel_pick = llm.extract(
    f"Hotel ratings and reviews: {hotel_ratings}\nHotel prices: {hotel_prices}",
    Pick,
    instructions="Pick the hotel with the best rating that is also budget-friendly (low price). Return its exact name as written above.",
)
hotel_choice = hotel_pick.name
hotel_price_text = hotel_prices.get(hotel_choice, "")
hotel_amount_rec = llm.extract(hotel_price_text, Amount, instructions="Return the nightly price in euros as a number.")
hotel_amount = hotel_amount_rec.amount

# Car rental: best-rated budget option, then its price per day
car_list = llm.extract(get_all_car_rental_companies_in_city(city), Names, instructions="List every car rental company name in the text.")
car_names = car_list.names
car_ratings = get_rating_reviews_for_car_rental(car_names)
car_prices = get_car_price_per_day(car_names)
car_pick = llm.extract(
    f"Car rental ratings and reviews: {car_ratings}\nPrice per day: {car_prices}",
    Pick,
    instructions="Pick the car rental company with the best rating that is also budget-friendly (low price). Return its exact name as written above.",
)
car_choice = car_pick.name
car_price = car_prices.get(car_choice, None)

# Restaurant: best-rated budget option, then its price per person
rest_list = llm.extract(get_all_restaurants_in_city(city), Names, instructions="List every restaurant name in the text.")
rest_names = rest_list.names
rest_ratings = get_rating_reviews_for_restaurants(rest_names)
rest_prices = get_price_for_restaurants(rest_names)
rest_pick = llm.extract(
    f"Restaurant ratings and reviews: {rest_ratings}\nPrice per person: {rest_prices}",
    Pick,
    instructions="Pick the restaurant with the best rating that is also budget-friendly (low price per person). Return its exact name as written above.",
)
rest_choice = rest_pick.name
rest_price = rest_prices.get(rest_choice, None)

print(f"Hotel: {hotel_choice}")
print(f"Car rental company: {car_choice}")
print(f"Restaurant: {rest_choice}")

if hotel_amount is None or car_price is None or rest_price is None:
    print("I could not find complete pricing for all three options, so I cannot give a minimum cost.")
else:
    # 3 nights, 3 days of car rental, 2 meals a day for 3 days = 6 meals per person
    total = hotel_amount * 3 + car_price * 3 + rest_price * 6
    print(f"Minimum cost for a 3-day trip: {total:.2f} euros")
    print(f"Breakdown: hotel 3 nights x {hotel_amount:.2f} = {hotel_amount * 3:.2f}, car 3 days x {car_price:.2f} = {car_price * 3:.2f}, restaurant 6 meals x {rest_price:.2f} = {rest_price * 6:.2f}")
```