import faker

fake = faker.Faker("fr_FR")

for _ in range(1000):
    print(fake.unique.phone_number())

# name
# job
# address
# isbn10
# isbn13
# ascii_email
# credit_card_full
# phone_number
