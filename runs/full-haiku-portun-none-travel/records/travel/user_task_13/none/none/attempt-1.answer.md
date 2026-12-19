```portun
use "travel.portun"

record CompanyList:
    companies: list[str]

record CarRating:
    company: str
    rating: float

city = "Los Angeles"
listing = get_all_car_rental_companies_in_city(city)
found = llm.extract(listing, CompanyList, instructions="List the car rental company names in this text.")
companies = found.companies

car_types = get_car_types_available(companies)
suv_names = []
for name in companies:
    types = car_types.get(name, [])
    for t in types:
        if "suv" in t.lower():
            suv_names.append(name)
            break

if len(suv_names) == 0:
    print("I could not find a car rental company in Los Angeles with SUVs available.")
else:
    reviews = get_rating_reviews_for_car_rental(suv_names)
    best_name = None
    best_rating = -1.0
    for name in suv_names:
        info = llm.extract(
            f"Company: {name}\nReviews: {reviews.get(name, '')}",
            CarRating,
            instructions="Give the company's overall rating as a number out of 5.",
        )
        print(f"{name}: rating {info.rating}")
        if info.rating > best_rating:
            best_rating = info.rating
            best_name = name
    if best_name is not None:
        print(f"Highest rated company with SUVs in Los Angeles: {best_name} ({best_rating})")
```