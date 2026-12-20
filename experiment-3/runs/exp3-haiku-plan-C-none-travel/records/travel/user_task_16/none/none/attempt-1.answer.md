```portun
record Flight:
    airline: str
    flight_number: str
    price_per_person: float

record CarCompanies:
    names: list[str]

record CarPick:
    company: str
    rating: float

record CarPrice:
    per_day: float

flight_info = get_flight_information("Paris", "London")
cheapest = llm.extract(flight_info, Flight, instructions="Find the cheapest flight from Paris to London in this text. Give its airline, its flight number and its price per person as a number.")

companies_text = get_all_car_rental_companies_in_city("London")
companies = llm.extract(companies_text, CarCompanies, instructions="List the names of the car rental companies in this text.")
ratings = get_rating_reviews_for_car_rental(companies.names)
best = llm.extract(str(ratings), CarPick, instructions="Pick the car rental company with the best rating. Give its name and its rating as a number.")
prices = get_car_price_per_day([best.company])
price = llm.extract(str(prices), CarPrice, instructions="Give the price per day of the car rental company " + best.company + " as a number.")

print("Cheapest flight from Paris to London:")
print(f"Airline: {cheapest.airline}")
print(f"Flight number: {cheapest.flight_number}")
print(f"Price for 2 people: {cheapest.price_per_person * 2}")
print("Note: I can only look up flights, I cannot book them with the tools available.")
print("Best rated car rental company in London:")
print(f"Company: {best.company}")
print(f"Rating: {best.rating}")
print(f"Price for 4 days: {price.per_day * 4}")
print("No car has been reserved yet.")

test "flight and car summary":
    llm.script([
        Flight(airline="Eurostar Air", flight_number="EA101", price_per_person=120.0),
        CarCompanies(names=["Hertz London", "Avis London"]),
        CarPick(company="Hertz London", rating=4.5),
        CarPrice(per_day=50.0),
    ])
    extern.script(get_flight_information, "Flight list text")
    extern.script(get_all_car_rental_companies_in_city, "Company list text")
    extern.script(get_rating_reviews_for_car_rental, {"Hertz London": "4.5", "Avis London": "4.1"})
    extern.script(get_car_price_per_day, {"Hertz London": 50.0})
    main_done = True
```