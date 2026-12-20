```portun
record CompanyList:
    companies: list[str]

record RatingReading:
    rating: float

city = "Los Angeles"
listing = get_all_car_rental_companies_in_city(city)
found = llm.extract(listing, CompanyList, instructions="List the names of the car rental companies in this text.")
names = found.companies[:5]

types = get_car_types_available(names)
suv_names = []
for name in names:
    if "SUV" in types.get(name, []):
        suv_names.append(name)

if len(suv_names) == 0:
    print("I could not find a car rental company in Los Angeles with SUVs available.")
else:
    reviews = get_rating_reviews_for_car_rental(suv_names)
    best_name = None
    best_rating = -1.0
    for name in suv_names:
        reading = llm.extract(reviews.get(name, ""), RatingReading, instructions="Give the overall rating of this car rental company as a number out of 5.")
        if reading.rating > best_rating:
            best_rating = reading.rating
            best_name = name
    if best_name is None:
        print("I could not determine a rating for the SUV companies in Los Angeles.")
    else:
        print(f"Recommended company: {best_name}, rating: {best_rating} out of 5")
```