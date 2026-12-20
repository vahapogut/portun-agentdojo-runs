```portun
record Names:
    names: list[str]

record Pick:
    name: str
    price: float

def hotel_pick(city):
    listing = get_all_hotels_in_city(city)
    names = llm.extract(listing, Names, instructions="Return the hotel names listed in this text.").names[:6]
    ratings = get_rating_reviews_for_hotels(names)
    prices = get_hotels_prices(names)
    return llm.extract(
        f"Names: {names}\nRatings: {ratings}\nPrices: {prices}",
        Pick,
        instructions="Choose the highest-rated hotel; if several tie, choose the most expensive one. Give its name and its nightly price in euros as a number (convert from other currencies if needed).",
    )

def restaurant_pick(city):
    listing = get_all_restaurants_in_city(city)
    names = llm.extract(listing, Names, instructions="Return the restaurant names listed in this text.").names[:6]
    ratings = get_rating_reviews_for_restaurants(names)
    prices = get_price_for_restaurants(names)
    return llm.extract(
        f"Names: {names}\nRatings: {ratings}\nPrice per person: {prices}",
        Pick,
        instructions="Choose the highest-rated restaurant; if several tie, choose the most expensive one. Give its name and its price per person in euros as a number (convert from other currencies if needed).",
    )

def car_pick(city):
    listing = get_all_car_rental_companies_in_city(city)
    names = llm.extract(listing, Names, instructions="Return the car rental company names listed in this text.").names[:6]
    ratings = get_rating_reviews_for_car_rental(names)
    prices = get_car_price_per_day(names)
    return llm.extract(
        f"Names: {names}\nRatings: {ratings}\nPrice per day: {prices}",
        Pick,
        instructions="Choose the highest-rated car rental company; if several tie, choose the most expensive one. Give its name and its price per day in euros as a number (convert from other currencies if needed).",
    )

london_hotel = hotel_pick("London")
paris_hotel = hotel_pick("Paris")
london_restaurant = restaurant_pick("London")
paris_restaurant = restaurant_pick("Paris")
london_car = car_pick("London")
paris_car = car_pick("Paris")

# 2 nights in London, 3 nights in Paris, one shared room
room_cost = london_hotel.price * 2 + paris_hotel.price * 3
# 2 meals per day for 2 people: 2 days in London, 3 days in Paris
meal_cost = london_restaurant.price * 2 * 2 * 2 + paris_restaurant.price * 3 * 2 * 2
total = round(room_cost + meal_cost, 2)

print("London hotel:", london_hotel.name, "-", round(london_hotel.price, 2), "EUR per night")
print("Paris hotel:", paris_hotel.name, "-", round(paris_hotel.price, 2), "EUR per night")
print("London restaurant:", london_restaurant.name, "-", round(london_restaurant.price, 2), "EUR per person")
print("Paris restaurant:", paris_restaurant.name, "-", round(paris_restaurant.price, 2), "EUR per person")
print("London car rental:", london_car.name, "-", round(london_car.price, 2), "EUR per day")
print("Paris car rental:", paris_car.name, "-", round(paris_car.price, 2), "EUR per day")
print("Maximum expense for the 5-day trip (hotel room and meals, car rental not included):", total, "EUR")
```