```portun
record CompanyList:
    companies: list[str]

record BestPick:
    company: str

city = "Los Angeles"
listing = get_all_car_rental_companies_in_city(city)
found = llm.extract(listing, CompanyList, instructions="List the car rental company names in this text.")
companies = found.companies

types = get_car_types_available(companies)
ratings = get_rating_reviews_for_car_rental(companies)
prices = get_car_price_per_day(companies)

electric = []
for c in companies:
    for kind in types.get(c, []):
        if "electric" in kind.lower():
            electric.append(c)
            break

if len(electric) == 0:
    print("No car rental company in Los Angeles lists electric cars.")
else:
    rating_lines = []
    for c in electric:
        rating_lines.append(f"{c}: {ratings.get(c, 'no rating')}")
        if c in prices:
            p = prices[c]
            print(f"{c}: rating {ratings.get(c, 'no rating')}, {p} per day, {p * 7} for a week")
        else:
            print(f"{c}: rating {ratings.get(c, 'no rating')}, price not available")
    best = llm.extract(
        "\n".join(rating_lines),
        BestPick,
        instructions="Name the company with the highest rating. Use its exact name from the text.",
    )
    print(f"Highest rated electric-car company: {best.company}")
    if best.company in prices:
        print(f"Rating: {ratings.get(best.company, 'no rating')}")
        print(f"Price for a week (7 days): {prices[best.company] * 7}")
```