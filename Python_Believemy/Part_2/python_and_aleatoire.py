import random

nb = random.randint(0, 100000000)
print(f"{nb}")

nb2 = random.randint(0, 1)
if nb2 == 0:
    print("Pile")
else:
    print("Face")
