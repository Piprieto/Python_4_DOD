import random
import string
from dataclasses import dataclass, field

def generate_id() -> str:
    return "".join(random.choices(string.ascii_lowercase, k=15))
"""random.choices(...) → selecciona letras aleatorias.
string.ascii_lowercase → contiene "abcdefghijklmnopqrstuvwxyz".
k=15 → genera 15 letras.
"".join(...) → une esas letras en un solo string."""

@dataclass
class Student:
    """@dataclass → transforma la clase automáticamente:
    crea el constructor (__init__)
    crea el __repr__ (lo que se imprime con print)
    class Student: → definimos la clase."""
    name: str
    surname: str
    active: bool = True
    login: str = field(init=False)
    """login NO se puede pasar al constructor,se creará después
    automáticamente, así evitamos que se pueda poner algo así:
        Student(......, login="algo")"""
    id: str = field(init=False)
    """lo mismo que login, no se puede inicializar desde fuera,
    se generará autmt"""

    def __post_init__(self):
        """Método especial de dataclass.Se ejecuta justo después 
        del __init__ automático.Aquí es donde generamos login e id."""
        self.login = self.name[0].upper() + self.surname.lower()
        self.id = generate_id()
