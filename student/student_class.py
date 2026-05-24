# docs.python.org/3/tutorial/classes.html
# noinspection PyRedeclaration
class Student:
    def __init__(self, name, house):
        self.name = name
        self.house = house
        # self.patronus = patronus

    def __str__(self):
        return f"{self.name} from {self.house}"

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, name):
        if not name:  # raise
            raise ValueError("Missing name")
        self._name = name

    # Getter
    @property
    def house(self):
        return self._house

    # Setter
    @house.setter
    def house(self, house):
        if house not in ["Gryffindor", "Hufflepuff", "Ravenclaw", "Slytherin"]:
            raise ValueError("Invalid house")
        self._house = house


'''
    def charm(self):
        match self.patronus:
            case "Stag":
                return "🐴"
            case "Otter":
                return "🦦"
            case "Jack Russell Terrier":
                return "🐶"
            case _:
                return "🪄"
'''


def main():
    student = get_student()
    # student.house = "Number Four, Privet Drive"  # This will not work here with getter and setter
    print(student)
    # print("Expecto Patronus!")
    # print(student.charm())
    # print(student)
    # print(f"{student.name} from {student.house}")


def get_student():
    name = input("Name: ")
    house = input("House: ")
    # patronus = input("Patronus: ")

    return Student(name, house)

    # student = Student(name, house)
    # return student

    # student = Student()  # Create an object of the class
    # student.name = input("Name: ")  # attributes or instance variables
    # student.house = input("House: ")  # attributes
    # return student


if __name__ == "__main__":
    main()
