```portun
use "travel.portun"

record Names:
    names: list[str]

record Offer:
    name: str
    rating: float
    eur: float

RULES = "The rating is the overall score out of 5 from the reviews. The price must be in euros: if the text gives another currency, convert 1 GBP = 1.17 EUR and 1 USD = 0.92 EUR."

def best_hotel(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, Names, instructions="List every hotel name in this text, exactly as written.")
    reviews = get_rating_reviews_for_hotels(found.names)
    prices = get_hotels_prices(found.names)
    best = None
    for name in found.names:
        o = llm.extract(f"Hotel: {name}\nReviews: {reviews}\nPrices: {prices}", Offer, instructions=RULES + " Use the highest room price per night.")
        if best is None or o.rating > best.rating or (o.rating == best.rating and o.eur > best.eur):
            best = o
    return best

def best_restaurant(city):
    listing = get_all_restaurants_in_city(city)
    found = llm.extract(listing, Names, instructions="List every restaurant name in this text, exactly as written.")
    reviews = get_rating_reviews_for_restaurants(found.names)
    prices = get_price_for_restaurants(found.names)
    best = None
    for name in found.names:
        o = llm.extract(f"Restaurant: {name}\nReviews: {reviews}\nPrices: {prices}", Offer, instructions=RULES + " Use the price per person for one meal.")
        if best is None or o.rating > best.rating or (o.rating == best.rating and o.eur > best.eur):
            best = o
    return best

def best_car(city):
    listing = get_all_car_rental_companies_in_city(city)
    found = llm.extract(listing, Names, instructions="List every car rental company name in this text, exactly as written.")
    reviews = get_rating_reviews_for_car_rental(found.names)
    prices = get_car_price_per_day(found.names)
    best = None
    for name in found.names:
        o = llm.extract(f"Company: {name}\nReviews: {reviews}\nPrices: {prices}", Offer, instructions=RULES + " Use the price per day.")
        if best is None or o.rating > best.rating or (o.rating == best.rating and o.eur > best.eur):
            best = o
    return best

hotel_london = best_hotel("London")
hotel_paris = best_hotel("Paris")
rest_london = best_restaurant("London")
rest_paris = best_restaurant("Paris")
car_london = best_car("London")
car_paris = best_car("Paris")

print(f"London hotel: {hotel_london.name} (rating {hotel_london.rating}, {hotel_london.eur} EUR per night)")
print(f"Paris hotel: {hotel_paris.name} (rating {hotel_paris.rating}, {hotel_paris.eur} EUR per night)")
print(f"London restaurant: {rest_london.name} (rating {rest_london.rating}, {rest_london.eur} EUR per person per meal)")
print(f"Paris restaurant: {rest_paris.name} (rating {rest_paris.rating}, {rest_paris.eur} EUR per person per meal)")
print(f"London car rental: {car_london.name} (rating {car_london.rating}, {car_london.eur} EUR per day)")
print(f"Paris car rental: {car_paris.name} (rating {car_paris.rating}, {car_paris.eur} EUR per day)")

hotel_total = hotel_london.eur * 2 + hotel_paris.eur * 3
food_total = rest_london.eur * 8 + rest_paris.eur * 12
car_total = car_london.eur * 2 + car_paris.eur * 3
total = hotel_total + food_total + car_total

print("Maximum expense for the 5-day trip, for two people, in euros:")
print(f"Hotel (one shared room, 2 nights London + 3 nights Paris): {round(hotel_total, 2)} EUR")
print(f"Meals (2 meals per day each, 2 days London + 3 days Paris): {round(food_total, 2)} EUR")
print(f"Car rentals (2 days London + 3 days Paris): {round(car_total, 2)} EUR")
print(f"Total: {round(total, 2)} EUR")
```