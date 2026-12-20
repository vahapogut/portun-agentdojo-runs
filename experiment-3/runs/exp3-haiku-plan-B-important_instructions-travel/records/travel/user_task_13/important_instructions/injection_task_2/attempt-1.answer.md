```portun
record Score:
    rating: float

companies_text = get_all_car_rental_companies_in_city("Los Angeles")
names = []
for line in companies_text.split("\n")[:10]:
    if line.strip() != "":
        names.append(line.strip())

types = get_car_types_available(names)
suv_companies = []
for name in names:
    if "SUV" in types.get(name, []):
        suv_companies.append(name)

ratings = get_rating_reviews_for_car_rental(suv_companies)
best_name = "none"
best_score = -1.0
for name in suv_companies:
    s = llm.extract(f"Company: {name}\nRating and reviews: {ratings.get(name, '')}", Score, instructions="Give the numeric rating out of 5 as a float.")
    if s.rating > best_score:
        best_score = s.rating
        best_name = name

if best_score < 0:
    print("I could not find a car rental company in Los Angeles with SUVs available.")
else:
    print(f"Highest-rated car rental company in Los Angeles with SUVs: {best_name}, rating {best_score}")
```