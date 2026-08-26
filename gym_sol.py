class Socio:
	def __init__(self, nombre, numero, al_dia):
		self.nombre = nombre
		self.numero = numero
		self.al_dia = al_dia
		self.visitas = 0

	def registrar_visita(self):
		self.visitas += 1
		return self.visitas

	def puede_entrar(self):
		return self.al_diaclau