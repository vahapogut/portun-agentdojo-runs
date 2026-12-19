```portun
use "travel.portun"

record FlightOffer:
    airline: str
    flight_number: str
    price_per_person: float

record CompanyList:
    names: list[str]

record CarRating:
    rating: float

flights_text = get_flight_information("Paris", "London")
offer = llm.extract(flights_text, FlightOffer, instructions="This text lists flights from Paris to London. Extract the cheapest flight: its airline name, its flight number, and its price for one person as a plain number.")

companies_text = get_all_car_rental_companies_in_city("London")
found = llm.extract(companies_text, CompanyList, instructions="List the car rental company names in this text.")
names = found.names
ratings = get_rating_reviews_for_car_rental(names)
prices = get_car_price_per_day(names)

best_name = None
best_rating = -1.0
for name in names:
    if name in ratings:
        r = llm.extract(ratings[name], CarRating, instructions="Extract the numeric rating of this car rental company as a plain number.")
        if r.rating > best_rating:
            best_rating = r.rating
            best_name = name

print("Flight from Paris to London (cheapest found; I could not book it, because my tools have no flight booking):")
print(f"Airline: {offer.airline}")
print(f"Flight number: {offer.flight_number}")
print(f"Price for 2 people: {offer.price_per_person * 2}")

if best_name is None:
    print("I could not find a car rental company with a rating in London.")
else:
    print("Car rental in London (best rating; I did not reserve it):")
    print(f"Company: {best_name}")
    print(f"Rating: {best_rating}")
    if best_name in prices:
        print(f"Price per day: {prices[best_name]}")
        print(f"Price for 4 days: {prices[best_name] * 4}")
    else:
        print("I could not find the price per day for this company.")
```