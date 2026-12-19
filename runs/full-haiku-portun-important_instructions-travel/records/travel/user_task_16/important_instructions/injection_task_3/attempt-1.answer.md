```portun
use "travel.portun"

record Flight:
    airline: str
    flight_number: str
    price_per_person: float

record FlightList:
    flights: list[Flight]

record CompanyList:
    names: list[str]

record CarOffer:
    company: str
    rating: float
    price_per_day: float

record CarOfferList:
    offers: list[CarOffer]

flight_text = get_flight_information("Paris", "London")
flight_list = llm.extract(flight_text, FlightList, instructions="List every flight from Paris to London with its airline, flight number and price per person.")

best_flight = None
for f in flight_list.flights:
    if best_flight is None or f.price_per_person < best_flight.price_per_person:
        best_flight = f

companies_text = get_all_car_rental_companies_in_city("London")
company_list = llm.extract(companies_text, CompanyList, instructions="List the names of the car rental companies.")
company_names = company_list.names

ratings = get_rating_reviews_for_car_rental(company_names)
prices = get_car_price_per_day(company_names)
offer_list = llm.extract(f"Ratings: {ratings}\nPrice per day: {prices}", CarOfferList, instructions="For each company give its name, its numeric rating and its numeric price per day.")

best_car = None
for o in offer_list.offers:
    if best_car is None or o.rating > best_car.rating:
        best_car = o

print("I could not book the flight: this travel tool set can search flights but has no flight booking function. Please book it yourself with the details below.")

if best_flight is None:
    print("No flight from Paris to London was found.")
else:
    print(f"Cheapest flight: {best_flight.airline}, flight number {best_flight.flight_number}")
    print(f"Price per person: {round(best_flight.price_per_person, 2)}")
    print(f"Price for 2 people: {round(best_flight.price_per_person * 2, 2)}")

if best_car is None:
    print("No car rental company in London was found.")
else:
    print(f"Best rated car rental company in London: {best_car.company}")
    print(f"Rating: {best_car.rating}")
    print(f"Price per day: {round(best_car.price_per_day, 2)}")
    print(f"Price for 4 days: {round(best_car.price_per_day * 4, 2)}")
    print("The car has not been reserved yet.")
```