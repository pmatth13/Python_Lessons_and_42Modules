import random
import faker

fake = faker.Faker("fr_FR")

eleves = [
    [fake.unique.name(), random.randint(0, 300)]
    for _ in range(100)
]

best = eleves[0]
for nom, note in eleves:
    if note > best[1]:
        best = [nom, note]

nom, note = best
print(f"Le meilleur élève est {nom} avec une note de {note} / 300")
