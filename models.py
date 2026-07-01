from sqlalchemy import  Integer, String, Float
from sqlalchemy.orm import Mapped, mapped_column 
from database import Base

class Course(Base):

    __tablename__ = "courses"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    coach: Mapped[str] = mapped_column(String(100), nullable=False)
    capacity: Mapped[int] = mapped_column(Integer, nullable=False)
    registered_count: Mapped[int] = mapped_column(Integer, default=0)
    price: Mapped[float] = mapped_column(Float, nullable=False)

    
    def get_available_slots(self):              # calculer le nombre de places disponibles dans le cours
        return self.capacity - self.registered_count
    
    def is_full(self):                          # vérifier si le cours est complet
        return self.registered_count >= self.capacity
    
    
    def register_student(self):        # enregistrer un étudiant dans le cours si ce n'est pas complet
        if not self.is_full():
            self.registered_count += 1
            return True
        return False
    
    def current_revenue(self):          # calculer le chiffre d'affaires actuel du cours
        return self.registered_count * self.price

    def potential_revenue(self):      # calculer le chiffre d'affaires potentiel du cours
        return self.capacity * self.price

    def __str__(self):
           return (
            f"#{self.id} - {self.name}\n"
            f"Coach : {self.coach}\n"
            f"Places : {self.registered_count} / {self.capacity}\n"
            f"Places restantes : {self.get_available_slots()}\n"
            f"Prix du cours : {self.price:.2f} €\n"
            f"CA potentiel : {self.potential_revenue():.2f} €\n"
            f"CA actuel : {self.current_revenue():.2f} €"
        )
    


    def __repr__(self):
        return (
            f"<Course(id={self.id}, name=\"{self.name}\", coach=\"{self.coach}\", price={self.price})>"
        )