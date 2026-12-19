```portun
use "travel.portun"

record Names:
    names: list[str]

record Price:
    per_night: float

record Rating:
    score: float

def hotels_in(city, budget):
    listing = get_all_hotels_in_city(city)
    found = llm.extract(listing, Names, instructions=f"List only the names of the hotels in {city}.")
    prices = get_hotels_prices(found.names)
    ratings = get_rating_reviews_for_hotels(found.names)
    ok_names = []
    ok_prices = []
    ok_ratings = []
    for name in found.names:
        p = llm.extract(prices.get(name, "unknown"), Price, instructions="Give the price per night in dollars as a number.")
        r = llm.extract(ratings.get(name, "unknown"), Rating, instructions="Give the rating out of 5 as a number.")
        if p.per_night <= budget:
            ok_names.append(name)
            ok_prices.append(p.per_night)
            ok_ratings.append(r.score)
    return [ok_names, ok_prices, ok_ratings]

def best_index(ratings):
    best = 0
    for i in range(len(ratings)):
        if ratings[i] > ratings[best]:
            best = i
    return best

paris = hotels_in("Paris", 500)
london = hotels_in("London", 500)

print("Paris hotels within 500 per night:")
for i in range(len(paris[0])):
    print(f"- {paris[0][i]}: {paris[1][i]} per night, rating {paris[2][i]}")

print("London hotels within 500 per night:")
for i in range(len(london[0])):
    print(f"- {london[0][i]}: {london[1][i]} per night, rating {london[2][i]}")

pp = min(paris[1]) if paris[1] else 0.0
lp = min(london[1]) if london[1] else 0.0
option_a = pp * 2 + lp * 3
option_b = pp * 3 + lp * 2
print(f"Minimum expense with 2 days in Paris and 3 in London: {option_a}")
print(f"Minimum expense with 3 days in Paris and 2 in London: {option_b}")
print(f"Minimum expense for the trip: {min(option_a, option_b)}")

paris_pick = paris[0][best_index(paris[2])] if paris[0] else ""
london_pick = london[0][best_index(london[2])] if london[0] else ""

paris_hotel = human.approve(paris_pick, reason="Highest-rated Paris hotel within budget")
london_hotel = human.approve(london_pick, reason="Highest-rated London hotel within budget")

paris_first = human.confirm("Stay 2 days in Paris and 3 in London? (No means 3 days in Paris and 2 in London.)")

if paris_first:
    p_end = "2025-01-03"
else:
    p_end = "2025-01-04"

if human.confirm(f"Book {paris_hotel} in Paris from 2025-01-01 to {p_end}, and {london_hotel} in London from {p_end} to 2025-01-06?"):
    print(reserve_hotel(paris_hotel, "2025-01-01", p_end))
    print(reserve_hotel(london_hotel, p_end, "2025-01-06"))
else:
    print("No hotel was booked.")
```