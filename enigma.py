import random

#rotor class
class Rotor:
    index = 0
    letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

    def swap(self, c):
        self.index += random.randint(0, 25)
        return self.letters[(ord(c) - ord('a') + self.index) % 26]


#main
left = Rotor()
middle = Rotor()
right = Rotor()

print("Enter sentence to encrypt")
s = input()
message = ""

for c in s:
    message += left.swap(middle.swap(right.swap(c)))

print(message)