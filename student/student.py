def main():
    student = get_student()
    if student["name"] == "Padma":
        student["house"] = "Ravenclaw"
    print(f"{student['name']} from {student['house']}")

    # if student[0] == "Padma":
    #    student[1] = "Ravenclaw"
    # name, house = get_student()  # return a 'tuple'
    # name = get_name()
    # house = get_house()
    # print(f"{student[0]} from {student[1]}")
    # print(f"{name} from {house}")  # return a 'tuple'


# noinspection PyRedundantParentheses
def get_student():
    name = input("Name: ")
    house = input("House: ")
    return {"name": name, "house": house}

    # noinspection PyDictCreation
    # student = {}
    # student["name"] = input("Name: ")
    # student["house"] = input("House: ")
    # return student

    # name = input("Name: ")
    # house = input("House: ")
    # return [name, house]  # This is a list
    # return (name, house)  # return a 'tuple'

# def get_name():
#    return input("Name: ")


# def get_house():
#    return input("House: ")



if __name__ == "__main__":
    main()
