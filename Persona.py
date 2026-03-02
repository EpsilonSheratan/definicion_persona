class Persona:
    especie = "humano"
    def __init__(self, nombre: str, edad: float):
        self.nombre = nombre
        self.edad = edad
        self.saludo()
    
    def saludo(self):
        print(self.nombre + " te saluda!")
    
    def mas_viejo(self, segunda_persona: "Persona") -> bool:
        return self.edad > segunda_persona.edad
    
persona_uno = Persona("Jonathan", 24)
persona_dos = Persona("Pepito", 18)

if persona_uno.mas_viejo(persona_dos):
    print(persona_uno.nombre + " es mayor que " + persona_dos.nombre)
else:
    print(persona_uno.nombre + " no es mayor que " + persona_dos.nombre)