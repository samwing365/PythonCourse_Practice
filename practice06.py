student_row1: dict = {"FirstName": "Joe", "LastName": "Biden"}
student_row2: dict = {"FirstName": "Joey", "LastName": "Wheeler"}
student_table: list = [student_row1, student_row2]

print(student_table)


def greet(name="Stranger"): #inside () is parameter, later on it would be argument when being used
    print("Hello", name)

greet()                         # outputs default defined at function creation
greet("Alice")                  # outputs hello alice because the argument is something diff

def give_meds(walk_in: str = "patient", meds: str = "Penicillin"):
    """
    This function displays a message giving meds to a patient.

    ChangeLog: (Who, When, What)
    Sam Nguyen, 7.3.26, Created Function

    :param walk_in: patient getting medicine
    :param meds: type of medicine given
    :return: None.
    """

    print("Give", meds, "to", walk_in)

give_meds()
give_meds(walk_in="Joe", meds="Ibuprofen")















