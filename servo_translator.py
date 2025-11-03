# Soumettez ce fichier via brightspace

# Vous ne devriez pas modifier la signature (nom, entrée, type de retour) de cette fonction.
def traduit(angle: float) -> int:
	"""
	Convertit un angle en degrés vers l'entrée correspondante
	pour la méthode duty_u16 de la classe servo

	Voir https://docs.micropython.org/en/latest/library/machine.PWM.html pour plus
	de détails sur la méthode duty_u16
	"""

	# Votre code ici
    # Limite angle entre 0 et 180
	if angle < 0:
		angle = 0
	elif angle > 180:
		angle = 180
    
	duty_min = 1638  # correspond à 500 µs
	duty_max = 8192  # correspond à 2500 µs
    
	duty_u16 = int(duty_min + (angle / 180.0) * (duty_max - duty_min))#  Calcul du duty_u16 en fonction de l'angle



	return duty_u16