import random

'''
class Hat:
    houses = ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]


    @classmethod
    def sorting(cls, name):
        print(name, "is in", random.choice(cls.houses))
'''

houses = ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]


def sorting(name):
    print(name, "is in", random.choice(houses))


sorting("Harry")