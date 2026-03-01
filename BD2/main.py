import sqlite_api
import back4app_api


def menu():

    while True:

        print("\n===== UNIVERSITY DATABASE =====")

        print("1 - Student average (SQLite)")
        print("2 - Student average (Back4App)")

        print("3 - Best student (SQLite)")
        print("4 - Best student (Back4App)")

        print("5 - Professor load (SQLite)")
        print("6 - Professor load (Back4App)")

        print("7 - Hardest course (SQLite)")
        print("8 - Hardest course (Back4App)")

        print("9 - Best professor (SQLite)")
        print("10 - Best professor (Back4App)")

        print("0 - Exit")

        choice = input("\nSelect option: ")

        if choice == "1":

            student_id = input("Student ID: ")
            print(sqlite_api.get_student_average(student_id))


        elif choice == "2":

            student_id = input("Student ObjectID: ")
            print(back4app_api.get_student_average(student_id))


        elif choice == "3":
            print(sqlite_api.get_best_student())


        elif choice == "4":
            print(back4app_api.get_best_student())


        elif choice == "5":
            print(sqlite_api.get_professor_load())


        elif choice == "6":
            print(back4app_api.get_professor_load())


        elif choice == "7":
            print(sqlite_api.get_hardest_course())


        elif choice == "8":
            print(back4app_api.get_hardest_course())


        elif choice == "9":
            print(sqlite_api.get_best_professor())


        elif choice == "10":
            print(back4app_api.get_best_professor())


        elif choice == "0":
            break


menu()