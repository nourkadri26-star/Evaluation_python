from course_service import create_course, get_all_courses, get_course_by_id, register_student_in_course
from database import Database


def display_menu():
    print("\n=== Studio Booking Manager ===")
    print("1. Créer un cours")
    print("2. Afficher les cours")
    print("3. Inscrire une personne à un cours")
    print("4. Afficher les cours complets")
    print("5. Quitter")


def main():
    database = Database()
    database.create_tables()

    while True:      # boucle infinie pour afficher le menu jusqu'à ce que l'utilisateur choisisse de quitter
        display_menu()
        choice = input("Votre choix: ")

        if choice == "1":
            name = input("Nom du cours: ")
            coach = input("Nom du coach: ")
            capacity = int(input("Capacité du cours: "))
            price = float(input("Prix du cours: "))
            course = create_course(name, coach, capacity, price)
            print(f"Cours créé avec succès: {course}")

        elif choice == "2":
            courses = get_all_courses()
            for course in courses:
                print(course)

        elif choice == "3":
            course_id = int(input("ID du cours pour l'inscription: "))
            success, message = register_student_in_course(course_id)
            print(message)

        elif choice == "4":
            courses = get_all_courses()
            full_courses = [course for course in courses if course.is_full()]
            if full_courses:
                print("Cours complets:")
                for course in full_courses:
                    print(course)
            else:
                print("Aucun cours complet.")

        elif choice == "5":
            print("Au revoir!")
            break

        else:
            print("Option invalide. Veuillez réessayer.")
