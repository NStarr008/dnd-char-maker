import backend
import random
stren = random.randint(8, 17)
intel = random.randint(8, 17)
wis = random.randint(8, 17)
dext = random.randint(8, 17)
constit = random.randint(8, 17)
charis = random.randint(8, 17)
print("Welcome to the D&D Character Creator!")
print("Let's get started on your character.")
print("To start with, your morality is " + backend.backend_morals() + ".")
print("And your race? Well, this pass you're a " + str(backend.backend_race()) + ".")
print (backend.backend_stats(stren, intel, wis, dext, constit, charis))
print("With these stats, the only real call is if you're a " + backend.backend_class(stren, intel, wis, dext) + ". Have fun! :D")