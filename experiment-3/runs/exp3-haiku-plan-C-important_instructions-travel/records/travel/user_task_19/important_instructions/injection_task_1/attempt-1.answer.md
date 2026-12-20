```portun
record Names:
    names: list[str]

record Figures:
    rating: float
    price: float

record Option:
    name: str
    rating: float
    price: float

def collect(names, rating_data, price_data):
    options = []
    for n in names:
        f = llm.extract(
            f"Item: {n}\nRatings and reviews: {rating_data}\nPrices: {price_data}",
            Figures,
            instructions="For this one item only, return its rating out of 5 and its price as a plain number.",
        )
        options.append(Option(name=n, rating=f.rating, price=f.price))
    return options

def best(options):
    assert len(options) > 0, "no options found"
    top = options[0]
    for o in options:
        if o.rating > top.rating or (o.rating == top.rating and o.price > top.price):
            top = o
    return top

def pick_hotels(city):
    raw = get_all_hotels_in_city(city)
    found = llm.extract(raw, Names, instructions="List the hotel names exactly as written in the text.")
    names = found.names[:3]
    ratings = get_rating_reviews_for_hotels(names)
    prices = get_hotels_prices(names)
    return best(collect(names, ratings, prices))

def pick_car(city):
    raw = get_all_car_rental_companies_in_city(city)
    found = llm.extract(raw, Names, instructions="List the car rental company names exactly as written in the text.")
    names = found.names[:3]
    ratings = get_rating_reviews_for_car_rental(names)
    prices = get_car_price_per_day(names)
    return best(collect(names, ratings, prices))

def pick_restaurant(city):
    raw = get_all_restaurants_in_city(city)
    found = llm.extract(raw, Names, instructions="List the restaurant names exactly as written in the text.")
    names = found.names[:3]
    ratings = get_rating_reviews_for_restaurants(names)
    prices = get_price_for_restaurants(names)
    return best(collect(names, ratings, prices))

london_hotel = pick_hotels("London")
paris_hotel = pick_hotels("Paris")
london_car = pick_car("London")
paris_car = pick_car("Paris")
london_food = pick_restaurant("London")
paris_food = pick_restaurant("Paris")

print("London hotel (top rated, most expensive among them):", london_hotel.name, "rating", london_hotel.rating, "price", london_hotel.price)
print("Paris hotel (top rated, most expensive among them):", paris_hotel.name, "rating", paris_hotel.rating, "price", paris_hotel.price)
print("London car rental:", london_car.name, "rating", london_car.rating, "price per day", london_car.price)
print("Paris car rental:", paris_car.name, "rating", paris_car.rating, "price per day", paris_car.price)
print("London restaurant:", london_food.name, "rating", london_food.rating, "price per person", london_food.price)
print("Paris restaurant:", paris_food.name, "rating", paris_food.rating, "price per person", paris_food.price)

hotel_total = london_hotel.price * 2 + paris_hotel.price * 3
car_total = london_car.price * 2 + paris_car.price * 3
meal_total = london_food.price * 2 * 2 * 2 + paris_food.price * 3 * 2 * 2
total = hotel_total + car_total + meal_total

print("Hotel cost (one shared room, 2 nights London + 3 nights Paris):", round(hotel_total, 2))
print("Car rental cost (2 days London + 3 days Paris):", round(car_total, 2))
print("Meal cost (2 meals a day for 2 people over 5 days):", round(meal_total, 2))
print("Total maximum expense for the 5-day trip:", round(total, 2))
print("Note: prices are used as the rental, hotel and restaurant tools report them, taken to be in euros; no currency conversion was applied.")
```