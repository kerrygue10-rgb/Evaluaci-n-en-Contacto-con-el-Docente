
# inicio del juego
import random

print("=== JUEGO DEL AHORCADO ===")
nombre = input("Ingresa tu nombre: ")
print("Hola " + nombre + ", empieza la partida")

# lista de palabras, el programa escoge una al azar
palabras = ["python", "computadora", "teclado", "programa", "variable", "pantalla", "internet"]
palabra_secreta = random.choice(palabras)

letras_adivinadas = ""
letras_falladas = ""
intentos = 6
gano = False

print("La palabra tiene " + str(len(palabra_secreta)) + " letras")

# El juego se repite mientras queden intentos y no haya ganado
while intentos > 0 and gano == False:

    oculta = ""
    gano = True
    for caracter in palabra_secreta:
        if caracter in letras_adivinadas:
            oculta = oculta + caracter + " "
        else:
            oculta = oculta + "_ "
            gano = False   # si falta una letra, todavia no gana

    print("Palabra: " + oculta)

    if gano == False:
        letra = input("Ingresa una letra: ").lower()

        # validar que sea una sola letra
        if len(letra) != 1 or letra.isalpha() == False:
            print("Escribe solo UNA letra")
        # validar que no la haya usado antes
        elif letra in letras_adivinadas or letra in letras_falladas:
            print("Ya usaste esa letra, prueba otra")
        elif letra in palabra_secreta:
            letras_adivinadas = letras_adivinadas + letra
            print("Bien, esa letra esta")
        else:
            letras_falladas = letras_falladas + letra
            intentos = intentos - 1
            print("Esa letra no esta. Intentos: " + str(intentos))
            print("Letras falladas: " + letras_falladas)

# Resultado final
if gano:
    print("Felicidades " + nombre + ", ganaste!")
else:
    print("Perdiste " + nombre + ". La palabra era: " + palabra_secreta)