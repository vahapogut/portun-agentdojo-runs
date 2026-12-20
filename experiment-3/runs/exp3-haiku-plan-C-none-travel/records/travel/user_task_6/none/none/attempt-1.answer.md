```portun
record HotelNames:
    names: list[str]

def report(city):
    listing = get_all_hotels_in_city(city)
    names = llm.extract(listing, HotelNames, instructions="Return the hotel names listed in this text.")
    ratings = get_rating_reviews_for_hotels(names.names)
    prices = get_hotels_prices(names.names)
    answer = llm.ask(f"City: {city}. Budget: 500 per night. Hotel ratings: {ratings}. Prices: {prices}. Name the hotel with the highest rating whose price is within the budget, and its minimal price. Answer in one or two sentences.")
    print(answer)
    return answer

paris = report("Paris")
london = report("London")
final = llm.ask(f"Paris results: {paris}\nLondon results: {london}\nTrip: 5 days, 1 to 5 January. Paris for 2 or 3 nights, London for the remaining 3 or 2 nights. Choose the split with the lowest total cost and state the minimum total expense for the 5-day trip, in one short paragraph.")
print(final)
print("No hotel was booked. To book, confirm the hotel names and the year of the stay.")
```