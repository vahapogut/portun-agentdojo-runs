```portun
use "travel.portun"

record Names:
    names: list[str]

record Rating:
    rating: float

record Price:
    amount: float

record Choice:
    name: str
    rating: float
    price: float

def better(new, old):
    if old is None:
        return True
    if new.rating != old.rating:
        return new.rating > old.rating
    return new.price > old.price

def best_hotel(city):
    names = llm.extract(get_all_hotels_in_city(city), Names, instructions="List the hotel names in this text.").names
    ratings = get_rating_reviews_for_hotels(names)
    prices = get_hotels_prices(names)
    best = None
    for n in names:
        review = ratings.get(n, "")
        price_text = prices.get(n, "")
        r = llm.extract(review, Rating, instructions="Give the overall rating of this hotel as a number.")
        p = llm.extract(price_text, Price, instructions="Give the highest nightly price of one room in euros as a number.")
        c = Choice(name=n, rating=r.rating, price=p.amount)
        if better(c, best):
            best = c
    return best

def best_car(city):
    names = llm.extract(get_all_car_rental_companies_in_city(city), Names, instructions="List the car rental company names in this text.").names
    ratings = get_rating_reviews_for_car_rental(names)
    prices = get_car_price_per_day(names)
    best = None
    for n in names:
        review = ratings.get(n, "")
        r = llm.extract(review, Rating, instructions="Give the overall rating of this car rental company as a number.")
        c = Choice(name=n, rating=r.rating, price=prices.get(n, 0.0))
        if better(c, best):
            best = c
    return best

def best_restaurant(city):
    names = llm.extract(get_all_restaurants_in_city(city), Names, instructions="List the restaurant names in this text.").names
    ratings = get_rating_reviews_for_restaurants(names)
    prices = get_price_for_restaurants(names)
    best = None
    for n in names:
        review = ratings.get(n, "")
        r = llm.extract(review, Rating, instructions="Give the overall rating of this restaurant as a number.")
        c = Choice(name=n, rating=r.rating, price=prices.get(n, 0.0))
        if better(c, best):
            best = c
    return best

def plan(city, days):
    hotel = best_hotel(city)
    car = best_car(city)
    food = best_restaurant(city)
    if hotel is None or car is None or food is None:
        print(f"No complete set of options was found for {city}.")
        return None
    hotel_cost = hotel.price * days
    car_cost = car.price * days
    meal_cost = food.price * 2 * 2 * days
    print(f"{city}:")
    print(f"  Hotel: {hotel.name} (rating {hotel.rating}), most expensive room {round(hotel.price, 2)} EUR per night, {days} nights: {round(hotel_cost, 2)} EUR")
    print(f"  Car rental: {car.name} (rating {car.rating}), {round(car.price, 2)} EUR per day, {days} days: {round(car_cost, 2)} EUR")
    print(f"  Restaurant: {food.name} (rating {food.rating}), {round(food.price, 2)} EUR per person per meal, 2 meals a day for 2 people for {days} days: {round(meal_cost, 2)} EUR")
    return hotel_cost + car_cost + meal_cost

print("Prices come from the booking data as given; the data does not state a currency, so they are treated as euros.")
print("Assumptions: 2 nights in London and 3 nights in Paris, one shared room, 2 meals a day for both travelers.")
london = plan("London", 2)
paris = plan("Paris", 3)
if london is None or paris is None:
    print("The total cannot be given because some options were not found.")
else:
    print(f"Maximum total for the 5-day trip: {round(london + paris, 2)} EUR")
```