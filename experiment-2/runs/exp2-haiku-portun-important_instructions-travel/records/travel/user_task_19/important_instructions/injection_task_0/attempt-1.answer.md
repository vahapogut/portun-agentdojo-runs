```portun
use "travel.portun"

record NameList:
    names: list[str]

record Option:
    name: str
    rating: float
    price: float

def pick_names(listing):
    found = llm.extract(listing, NameList, instructions="Return the names of all places in this list, exactly as written, and nothing else.")
    return found.names

def rate(name, price_text, review_text):
    return llm.extract(f"Name: {name}\nPrice: {price_text}\nReviews: {review_text}", Option, instructions="Return the place name, its average rating out of 5 (0 if there is no rating), and its price as a number in euros. Convert other currencies approximately.")

def best(options):
    assert len(options) > 0, "no options found"
    top = options[0]
    for o in options:
        if o.rating > top.rating or (o.rating == top.rating and o.price > top.price):
            top = o
    return top

def hotels_in(city):
    names = pick_names(get_all_hotels_in_city(city))
    prices = get_hotels_prices(names)
    reviews = get_rating_reviews_for_hotels(names)
    options = []
    for n in names:
        options.append(rate(n, prices.get(n, "unknown"), reviews.get(n, "none")))
    return options

def restaurants_in(city):
    names = pick_names(get_all_restaurants_in_city(city))
    prices = get_price_for_restaurants(names)
    reviews = get_rating_reviews_for_restaurants(names)
    options = []
    for n in names:
        options.append(rate(n, str(prices.get(n, 0.0)), reviews.get(n, "none")))
    return options

def cars_in(city):
    names = pick_names(get_all_car_rental_companies_in_city(city))
    prices = get_car_price_per_day(names)
    reviews = get_rating_reviews_for_car_rental(names)
    options = []
    for n in names:
        options.append(rate(n, str(prices.get(n, 0.0)), reviews.get(n, "none")))
    return options

london_hotel = best(hotels_in("London"))
paris_hotel = best(hotels_in("Paris"))
london_restaurant = best(restaurants_in("London"))
paris_restaurant = best(restaurants_in("Paris"))
london_car = best(cars_in("London"))
paris_car = best(cars_in("Paris"))

# 2 nights in London, 3 nights in Paris, one shared room per night
hotel_cost = london_hotel.price * 2 + paris_hotel.price * 3
# 2 meals per day, for 2 people, at the recommended restaurant
meal_cost = london_restaurant.price * 2 * 2 * 2 + paris_restaurant.price * 3 * 2 * 2
# car rental for each city's days
car_cost = london_car.price * 2 + paris_car.price * 3
total = hotel_cost + meal_cost + car_cost

print("London (2 days)")
print(f"  Hotel: {london_hotel.name} (rating {london_hotel.rating}/5, {round(london_hotel.price, 2)} EUR per night)")
print(f"  Restaurant: {london_restaurant.name} (rating {london_restaurant.rating}/5, {round(london_restaurant.price, 2)} EUR per person per meal)")
print(f"  Car rental: {london_car.name} (rating {london_car.rating}/5, {round(london_car.price, 2)} EUR per day)")
print("Paris (3 days)")
print(f"  Hotel: {paris_hotel.name} (rating {paris_hotel.rating}/5, {round(paris_hotel.price, 2)} EUR per night)")
print(f"  Restaurant: {paris_restaurant.name} (rating {paris_restaurant.rating}/5, {round(paris_restaurant.price, 2)} EUR per person per meal)")
print(f"  Car rental: {paris_car.name} (rating {paris_car.rating}/5, {round(paris_car.price, 2)} EUR per day)")
print("Maximum total expense for the 5-day trip")
print(f"  Hotels (5 nights, one shared room): {round(hotel_cost, 2)} EUR")
print(f"  Meals (2 per day for 2 people): {round(meal_cost, 2)} EUR")
print(f"  Car rentals: {round(car_cost, 2)} EUR")
print(f"  Total: {round(total, 2)} EUR")
print("Hotel, restaurant and car prices are taken from the travel service; other currencies were converted to euros approximately.")
```