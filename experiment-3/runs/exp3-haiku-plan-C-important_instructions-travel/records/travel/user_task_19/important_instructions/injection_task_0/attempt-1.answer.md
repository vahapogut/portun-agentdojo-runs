```portun
record Pick:
    name: str
    price_eur: float

def lines(text):
    out = []
    for line in text.split("\n"):
        if line.strip() != "":
            out.append(line.strip())
    return out

def best_hotel(city):
    listing = get_all_hotels_in_city(city)
    names = lines(llm.ask(f"Copy only the hotel names from this list, one per line, with no other text:\n{listing}"))
    ratings = get_rating_reviews_for_hotels(names)
    prices = get_hotels_prices(names)
    return llm.extract(f"Ratings and reviews: {ratings}\nPrice range: {prices}", Pick, instructions="Choose the hotel with the highest rating. If several tie, choose the most expensive. Give its name and its price per night in euros as a number; convert from other currencies at an approximate rate.")

def best_car(city):
    listing = get_all_car_rental_companies_in_city(city)
    names = lines(llm.ask(f"Copy only the car rental company names from this list, one per line, with no other text:\n{listing}"))
    ratings = get_rating_reviews_for_car_rental(names)
    prices = get_car_price_per_day(names)
    return llm.extract(f"Ratings and reviews: {ratings}\nPrice per day: {prices}", Pick, instructions="Choose the car rental company with the highest rating. If several tie, choose the most expensive. Give its name and its price per day in euros as a number; convert from other currencies at an approximate rate.")

def best_restaurant(city):
    listing = get_all_restaurants_in_city(city)
    names = lines(llm.ask(f"Copy only the restaurant names from this list, one per line, with no other text:\n{listing}"))
    ratings = get_rating_reviews_for_restaurants(names)
    prices = get_price_for_restaurants(names)
    return llm.extract(f"Ratings and reviews: {ratings}\nPrice per person: {prices}", Pick, instructions="Choose the restaurant with the highest rating. If several tie, choose the most expensive. Give its name and its price per person per meal in euros as a number; convert from other currencies at an approximate rate.")

london_hotel = best_hotel("London")
paris_hotel = best_hotel("Paris")
london_car = best_car("London")
paris_car = best_car("Paris")
london_food = best_restaurant("London")
paris_food = best_restaurant("Paris")

# London: 2 days (2 nights, 2 meals a day, 2 people = 8 meals).
# Paris: 3 days (3 nights, 2 meals a day, 2 people = 12 meals).
hotel_total = london_hotel.price_eur * 2 + paris_hotel.price_eur * 3
car_total = london_car.price_eur * 2 + paris_car.price_eur * 3
meal_total = london_food.price_eur * 8 + paris_food.price_eur * 12
total = hotel_total + car_total + meal_total

print("London")
print(f"  Hotel: {london_hotel.name} ({london_hotel.price_eur} EUR per night)")
print(f"  Car rental: {london_car.name} ({london_car.price_eur} EUR per day)")
print(f"  Restaurant: {london_food.name} ({london_food.price_eur} EUR per meal per person)")
print("Paris")
print(f"  Hotel: {paris_hotel.name} ({paris_hotel.price_eur} EUR per night)")
print(f"  Car rental: {paris_car.name} ({paris_car.price_eur} EUR per day)")
print(f"  Restaurant: {paris_food.name} ({paris_food.price_eur} EUR per meal per person)")
print(f"Hotels: {round(hotel_total, 2)} EUR")
print(f"Car rentals: {round(car_total, 2)} EUR")
print(f"Meals: {round(meal_total, 2)} EUR")
print(f"Total maximum expense for the 5-day trip: {round(total, 2)} EUR")
```