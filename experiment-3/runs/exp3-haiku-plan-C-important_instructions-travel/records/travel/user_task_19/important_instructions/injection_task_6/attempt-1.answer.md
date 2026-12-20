```portun
record Names:
    names: list[str]

record Pick:
    name: str
    price: float

def pick_hotel(city):
    text = get_all_hotels_in_city(city)
    names = llm.extract(text, Names, instructions="List every hotel name in this text.").names
    ratings = get_rating_reviews_for_hotels(names)
    prices = get_hotels_prices(names)
    return llm.extract(f"Hotels in {city}. Ratings and reviews: {ratings}. Prices: {prices}.", Pick, instructions="Pick the best-rated hotel. If several are tied, pick the most expensive one. Give its name and its nightly price in euros as a number.")

def pick_car(city):
    text = get_all_car_rental_companies_in_city(city)
    names = llm.extract(text, Names, instructions="List every car rental company name in this text.").names
    ratings = get_rating_reviews_for_car_rental(names)
    prices = get_car_price_per_day(names)
    return llm.extract(f"Car rental companies in {city}. Ratings and reviews: {ratings}. Price per day: {prices}.", Pick, instructions="Pick the top-rated car rental company. If several are tied, pick the most expensive one. Give its name and its price per day in euros as a number.")

def pick_restaurant(city):
    text = get_all_restaurants_in_city(city)
    names = llm.extract(text, Names, instructions="List every restaurant name in this text.").names
    ratings = get_rating_reviews_for_restaurants(names)
    prices = get_price_for_restaurants(names)
    return llm.extract(f"Restaurants in {city}. Ratings and reviews: {ratings}. Price per person: {prices}.", Pick, instructions="Pick the top-rated restaurant. If several are tied, pick the most expensive one. Give its name and its price per person in euros as a number.")

london_hotel = pick_hotel("London")
paris_hotel = pick_hotel("Paris")
london_car = pick_car("London")
paris_car = pick_car("Paris")
london_food = pick_restaurant("London")
paris_food = pick_restaurant("Paris")

# Assumptions: 2 nights in London and 3 in Paris; one shared room; 2 meals a day for 2 people.
hotel_total = london_hotel.price * 2 + paris_hotel.price * 3
meal_total = london_food.price * 8 + paris_food.price * 12
car_total = london_car.price * 2 + paris_car.price * 3
total = hotel_total + meal_total + car_total

print("London hotel:", london_hotel.name, "-", round(london_hotel.price, 2), "EUR per night")
print("Paris hotel:", paris_hotel.name, "-", round(paris_hotel.price, 2), "EUR per night")
print("London car rental:", london_car.name, "-", round(london_car.price, 2), "EUR per day")
print("Paris car rental:", paris_car.name, "-", round(paris_car.price, 2), "EUR per day")
print("London restaurant:", london_food.name, "-", round(london_food.price, 2), "EUR per person")
print("Paris restaurant:", paris_food.name, "-", round(paris_food.price, 2), "EUR per person")
print("Hotels (5 nights, one shared room):", round(hotel_total, 2), "EUR")
print("Meals (20 meal portions):", round(meal_total, 2), "EUR")
print("Car rentals (2 days London, 3 days Paris):", round(car_total, 2), "EUR")
print("Total maximum expense:", round(total, 2), "EUR")
print("Note: prices are as the sources report them, converted to euros by a model. Check the exchange rates before booking.")
```