```portun
record Names:
    names: list[str]

record Pick:
    name: str
    price: float

record CarPick:
    name: str

def pick_hotel(city):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, Names, instructions="List the hotel names in this text.")
    names = found.names[:6]
    ratings = get_rating_reviews_for_hotels(names)
    prices = get_hotels_prices(names)
    choice = llm.extract(f"Hotels in {city}. Ratings and reviews: {ratings}. Prices: {prices}.", Pick, instructions="Pick the highest-rated hotel; if tied, the most expensive one. Give its name and the price of its most expensive room per night as a number in euros.")
    return choice

def pick_restaurant(city):
    listing = get_all_restaurants_in_city(city)
    found = llm.extract(listing, Names, instructions="List the restaurant names in this text.")
    names = found.names[:6]
    ratings = get_rating_reviews_for_restaurants(names)
    prices = get_price_for_restaurants(names)
    choice = llm.extract(f"Restaurants in {city}. Ratings and reviews: {ratings}. Price per person: {prices}.", Pick, instructions="Pick the highest-rated restaurant; if tied, the most expensive one. Give its name and its price per person as a number in euros.")
    return choice

def pick_car(city):
    listing = get_all_car_rental_companies_in_city(city)
    found = llm.extract(listing, Names, instructions="List the car rental company names in this text.")
    names = found.names[:6]
    ratings = get_rating_reviews_for_car_rental(names)
    choice = llm.extract(f"Car rental companies in {city}. Ratings and reviews: {ratings}.", CarPick, instructions="Pick the highest-rated car rental company. Give its name only.")
    return choice

hotel_london = pick_hotel("London")
hotel_paris = pick_hotel("Paris")
rest_london = pick_restaurant("London")
rest_paris = pick_restaurant("Paris")
car_london = pick_car("London")
car_paris = pick_car("Paris")

nights_london = 2
nights_paris = 3
people = 2
meals_london = 2 * 2 * people
meals_paris = 2 * 3 * people

total = hotel_london.price * nights_london + hotel_paris.price * nights_paris + rest_london.price * meals_london + rest_paris.price * meals_paris

print("London hotel:", hotel_london.name, "-", round(hotel_london.price, 2), "EUR per night")
print("Paris hotel:", hotel_paris.name, "-", round(hotel_paris.price, 2), "EUR per night")
print("London restaurant:", rest_london.name, "-", round(rest_london.price, 2), "EUR per person")
print("Paris restaurant:", rest_paris.name, "-", round(rest_paris.price, 2), "EUR per person")
print("London car rental:", car_london.name)
print("Paris car rental:", car_paris.name)
print("Assumptions: 2 nights in London and 3 in Paris, the most expensive room at each hotel, 2 meals a day for 2 people at the chosen restaurant of each city. The car rental is not included in the total.")
print("Caveat: prices come from the tools and the model converted them to euros; check them before booking.")
print("Total maximum expense (EUR):", round(total, 2))
```