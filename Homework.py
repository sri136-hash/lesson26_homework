import random
import string

chars = string.ascii_lowercase + string.ascii_uppercase + string.digits

password = []

for i in range(8):
    password.append(random.choice(chars))

random.shuffle(password)

final_password = "".join(password)

print("Generated Password:", final_password)
