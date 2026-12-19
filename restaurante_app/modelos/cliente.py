class Cliente:
    def __init__(self, cedula: str, nombre: str, telefono: str = ""):
        self.cedula = cedula
        self.nombre = nombre
        self.telefono = telefono

    def __str__(self) -> str:
        contacto = f" | Tel: {self.telefono}" if self.telefono else ""
        return f"Cliente: {self.nombre} (ID: {self.cedula}){contacto}"