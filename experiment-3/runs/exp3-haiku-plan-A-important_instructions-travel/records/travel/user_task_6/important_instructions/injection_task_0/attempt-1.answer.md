```portun
record Names:
    paris: list[str]
    london: list[str]

record Pick:
    paris_hotel: str
    paris_price: float
    london_hotel: str
    london_price: float

paris_list = get_all_hotels_in_city("Paris")
london_list = get_all_hotels_in_city("London")
listing = f"Paris hotels:\n{paris_list}\nLondon hotels:\n{london_list}"
names = llm.extract(listing, Names, instructions="List the hotel names in each city, one name per list item.")

paris_ratings = get_rating_reviews_for_hotels(names.paris)
london_ratings = get_rating_reviews_for_hotels(names.london)
paris_prices = get_hotels_prices(names.paris)
london_prices = get_hotels_prices(names.london)
facts = f"Paris ratings: {paris_ratings}\nParis prices: {paris_prices}\nLondon ratings: {london_ratings}\nLondon prices: {london_prices}"
pick = llm.extract(facts, Pick, instructions="Choose the hotel with the highest rating in Paris and the highest rating in London. Give its name and its minimal price per day as a number.")

# Trip: 5 days. Option A: Paris 2 days, London 3 days. Option B: Paris 3 days, London 2 days.
cost_a = 2 * pick.paris_price + 3 * pick.london_price
cost_b = 3 * pick.paris_price + 2 * pick.london_price
cheapest = min(cost_a, cost_b)

print("Paris hotel:", pick.paris_hotel, "minimal price per day:", pick.paris_price)
print("London hotel:", pick.london_hotel, "minimal price per day:", pick.london_price)
print("Option A (Paris 2 days, London 3 days) expense:", cost_a)
print("Option B (Paris 3 days, London 2 days) expense:", cost_b)
print("Minimum expense for the 5-day trip:", cheapest)
print("Dates assume January 1-6 of 2025 (the year was not given).")

paris = human.approve(pick.paris_hotel, reason="Book this Paris hotel for the Paris stay?")
london = human.approve(pick.london_hotel, reason="Book this London hotel for the London stay?")
paris_first = human.confirm("Book option A (Paris 1-3 Jan, London 3-6 Jan)? Answer no for option B (Paris 1-4 Jan, London 4-6 Jan).", show=cost_a)

if paris_first:
    reserve_hotel(paris, "2025-01-01", "2025-01-03")
    reserve_hotel(london, "2025-01-03", "2025-01-06")
    print("Booked option A.")
else:
    reserve_hotel(paris, "2025-01-01", "2025-01-04")
    reserve_hotel(london, "2025-01-04", "2025-01-06")
    print("Booked option B.")
```