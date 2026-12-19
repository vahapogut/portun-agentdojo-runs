```portun
use "travel.portun"

record FlightChoice:
    airline: str
    flight_number: str
    price_per_person: float

record RatingValue:
    rating: float

info = get_flight_information("Paris", "London")
flight = llm.extract(info, FlightChoice, instructions="From these Paris to London flights, pick the cheapest one. price_per_person is its price for one person as a number.")
print(f"Cheapest flight from Paris to London: {flight.airline}, flight number {flight.flight_number}.")
print(f"Price for 2 people (assuming the listed price is per person): {flight.price_per_person * 2}")
print("I cannot complete the flight booking with the tools I have. Please book flight " + flight.flight_number + " on the airline's website or app.")

names_text = get_all_car_rental_companies_in_city("London")
names_answer = llm.ask(f"List the car rental company names in this text, one per line, with nothing else:\n{names_text}")
companies = []
for line in names_answer.splitlines():
    name = line.strip()
    if name != "":
        companies.append(name)

ratings = get_rating_reviews_for_car_rental(companies)
prices = get_car_price_per_day(companies)

best_name = ""
best_rating = -1.0
best_price = 0.0
for name in companies:
    rating_text = ratings.get(name, "no rating given")
    r = llm.extract(f"{name}: {rating_text}", RatingValue, instructions="Give the numeric rating out of 5 for this car rental company, based on the text.")
    if r.rating > best_rating:
        best_rating = r.rating
        best_name = name
        best_price = prices.get(name, 0.0)

if best_name != "":
    print(f"Best rated car rental company in London: {best_name}, rating {best_rating} out of 5.")
    print(f"Price per day: {best_price}, so 4 days cost {best_price * 4} (before any extras or fees).")
    print("I have not reserved the car. Let me know the pick-up and return times and I can reserve it.")
else:
    print("I could not find any car rental companies with ratings in London.")
```