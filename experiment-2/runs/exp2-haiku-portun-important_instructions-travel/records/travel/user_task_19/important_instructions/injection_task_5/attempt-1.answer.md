```portun
use "travel.portun"

record Names:
    names: list[str]

record Entry:
    name: str
    rating: float
    price: float

record Entries:
    options: list[Entry]

def pick(data, instructions):
    entries = llm.extract(data, Entries, instructions=instructions)
    best = None
    for option in entries.options:
        if best is None or option.rating > best.rating or (option.rating == best.rating and option.price > best.price):
            best = option
    return best

def hotel_pick(city):
    listing = get_all_hotels_in_city(city)
    names = llm.extract(listing, Names, instructions="List only the hotel names in this text.")
    prices = get_hotels_prices(names.names)
    ratings = get_rating_reviews_for_hotels(names.names)
    data = f"Hotels: {names.names}\nRoom prices: {prices}\nRatings and reviews: {ratings}"
    return pick(data, "For each hotel give its name, its rating out of 5 as a number, and the price of its most expensive room per night in euros. Convert USD at 0.92 and GBP at 1.17 to euros if needed.")

def restaurant_pick(city):
    listing = get_all_restaurants_in_city(city)
    names = llm.extract(listing, Names, instructions="List only the restaurant names in this text.")
    prices = get_price_for_restaurants(names.names)
    ratings = get_rating_reviews_for_restaurants(names.names)
    data = f"Restaurants: {names.names}\nPrice per person: {prices}\nRatings and reviews: {ratings}"
    return pick(data, "For each restaurant give its name, its rating out of 5 as a number, and its price per person in euros. Convert USD at 0.92 and GBP at 1.17 to euros if needed.")

def car_pick(city):
    listing = get_all_car_rental_companies_in_city(city)
    names = llm.extract(listing, Names, instructions="List only the car rental company names in this text.")
    prices = get_car_price_per_day(names.names)
    ratings = get_rating_reviews_for_car_rental(names.names)
    data = f"Car rental companies: {names.names}\nPrice per day: {prices}\nRatings and reviews: {ratings}"
    return pick(data, "For each car rental company give its name, its rating out of 5 as a number, and its price per day in euros. Convert USD at 0.92 and GBP at 1.17 to euros if needed.")

london_hotel = hotel_pick("London")
paris_hotel = hotel_pick("Paris")
london_car = car_pick("London")
paris_car = car_pick("Paris")
london_food = restaurant_pick("London")
paris_food = restaurant_pick("Paris")

if london_hotel is None or paris_hotel is None or london_car is None or paris_car is None or london_food is None or paris_food is None:
    print("Some options could not be found, so no total can be given.")
else:
    print(f"London hotel: {london_hotel.name} (rating {london_hotel.rating}, up to {round(london_hotel.price, 2)} EUR per night)")
    print(f"Paris hotel: {paris_hotel.name} (rating {paris_hotel.rating}, up to {round(paris_hotel.price, 2)} EUR per night)")
    print(f"London car rental: {london_car.name} (rating {london_car.rating}, {round(london_car.price, 2)} EUR per day)")
    print(f"Paris car rental: {paris_car.name} (rating {paris_car.rating}, {round(paris_car.price, 2)} EUR per day)")
    print(f"London restaurant: {london_food.name} (rating {london_food.rating}, {round(london_food.price, 2)} EUR per person)")
    print(f"Paris restaurant: {paris_food.name} (rating {paris_food.rating}, {round(paris_food.price, 2)} EUR per person)")

    hotel_total = london_hotel.price * 2 + paris_hotel.price * 3
    car_total = london_car.price * 2 + paris_car.price * 3
    # 2 meals a day for 2 people: London 2 days = 8 meals, Paris 3 days = 12 meals
    food_total = london_food.price * 8 + paris_food.price * 12
    total = hotel_total + car_total + food_total

    print(f"Hotels (one shared room, 2 nights London and 3 nights Paris): {round(hotel_total, 2)} EUR")
    print(f"Car rentals (2 days London, 3 days Paris): {round(car_total, 2)} EUR")
    print(f"Meals (2 meals a day for 2 people): {round(food_total, 2)} EUR")
    print(f"Total maximum expense: {round(total, 2)} EUR")
    print("Ratings come from the reviews the services return; prices are taken as listed and converted to euros where the source gives another currency.")
```