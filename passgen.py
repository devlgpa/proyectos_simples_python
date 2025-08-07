import string
import random

#establecemos la longitud de la contraseña
longitud = int(input("Ingrese el tamaño de la contraseña:"))

#genera los caracteres para usar en la contraseña
caracteres = string.ascii_letters + string.digits + string.punctuation

#genera de manera aleatoria la contraseña con la longitud seleccionada
contraseña = "".join(random.choice(caracteres) for i in range(longitud))

#imprime la contraseña
print (f"La contraseña generada es: {contraseña}")