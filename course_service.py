from models import Course
from database import Database


def create_course(name: str, coach: str, capacity: int, price: float):
    database = Database()
    session = database.create_session()
    
    new_course = Course(
        name=name, 
        coach=coach, 
        capacity=capacity, 
        price=price
        )
    session.add(new_course)         # préparer l'ajout du nouveau cours mais ne pas encore l'enregistrer
    session.commit()                # enregistrer le nouveau cours dans la base de données
    
    session.close()                 # fermer la session pour libérer les ressources
    return new_course

def get_all_courses():              # récupérer tous les cours de la base de données 
    database = Database()
    session = database.create_session()   # créer une session pour interagir avec la base de données
    
    courses = session.query(Course).all()  # récupérer tous les cours de la base de données
    
    session.close()                         # fermer la session pour libérer les ressources
    return courses  

def get_course_by_id(course_id: int):  # récupérer un cours spécifique par son ID
    database = Database()
    session = database.create_session()   # créer une session pour interagir avec la base de données
    
    course = session.query(Course).filter(Course.id == course_id).first()  # récupérer le cours correspondant à l'ID
    
    session.close()                         # fermer la session pour libérer les ressources
    return course

def register_student_in_course(course_id: int):  # enregistrer un étudiant dans un cours 
    database = Database()
    session = database.create_session()   # créer une session pour interagir avec la base de données
    
    course = session.query(Course).filter(Course.id == course_id).first()  # récupérer le cours correspondant à l'ID
    
    if not course:                         # vérifier si le cours existe
        session.close()                    # fermer la session pour libérer les ressources
        return False, "Le cours n'existe pas."
    
    if course.is_full():                   # vérifier si le cours est complet
        session.close()                    # fermer la session pour libérer les ressources
        return False, "Le cours est complet."
    
    course.register_student()              # enregistrer l'étudiant dans le cours
    session.commit()                       # enregistrer les modifications dans la base de données
    
    session.close()                        # fermer la session pour libérer les ressources
    return True, "Étudiant enregistré avec succès."
