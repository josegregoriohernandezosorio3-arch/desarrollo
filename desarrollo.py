# Sistema Didáctico de Desarrollo Personal y Profesional

import os

# Base de datos simulada (usuarios y sus progresos)
usuarios = {}

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def mostrar_titulo(titulo):
    print("\n" + "="*60)
    print(f"   {titulo.upper()}")
    print("="*60)

def registro_usuario():
    mostrar_titulo("Identificación de persona")
    nombre = input("📛 ¿Cómo te llamas? ").strip()
    if nombre in usuarios:
        print(f"\n✅ Bienvenido de nuevo, {nombre}.")
    else:
        usuarios[nombre] = {"temas_vistos": []}
        print(f"\n🎉 ¡Registrado exitosamente! Hola {nombre}.")
    return nombre

def mostrar_menu_principal(nombre):
    while True:
        mostrar_titulo(f"Menú principal - {nombre}")
        print("""
        🌟 TEMAS DE DESARROLLO PERSONAL Y PROFESIONAL 🌟

        1. 🧠 Autoconcepto
        2. 🌱 Formación personal
        3. 💼 Formación profesional
        4. 🚀 Autorrealización
        5. 🔍 Autoconceptuación (profundización)
        6. 📊 Mi progreso
        7. ❌ Salir
        """)
        opcion = input("👉 Elige una opción (1-7): ")

        if opcion == "1":
            tema_autoconcepto(nombre)
        elif opcion == "2":
            tema_formacion_personal(nombre)
        elif opcion == "3":
            tema_formacion_profesional(nombre)
        elif opcion == "4":
            tema_autorrealizacion(nombre)
        elif opcion == "5":
            tema_autoconceptuacion(nombre)
        elif opcion == "6":
            ver_progreso(nombre)
        elif opcion == "7":
            print(f"\n👋 ¡Hasta luego, {nombre}! Sigue creciendo cada día.")
            break
        else:
            print("\n⚠️ Opción no válida. Intenta de nuevo.")
        input("\n🔁 Presiona Enter para continuar...")

def marcar_tema_visto(nombre, tema):
    if tema not in usuarios[nombre]["temas_vistos"]:
        usuarios[nombre]["temas_vistos"].append(tema)

def ver_progreso(nombre):
    mostrar_titulo("Tu progreso")
    vistos = usuarios[nombre]["temas_vistos"]
    total_temas = ["Autoconcepto", "Formación personal", "Formación profesional", "Autorrealización", "Autoconceptuación"]
    print(f"\n📌 Temas vistos por {nombre}: {len(vistos)} de {len(total_temas)}\n")
    for tema in total_temas:
        if tema in vistos:
            print(f"✅ {tema}")
        else:
            print(f"❌ {tema}")

def tema_autoconcepto(nombre):
    mostrar_titulo("Autoconcepto")
    print("""
    📖 ¿QUÉ ES EL AUTOCONCEPTO?
    Es la imagen que tienes de ti mismo/a. Incluye tus creencias, cualidades,
    defectos, habilidades y valores.

    🔍 EJEMPLO DIDÁCTICO:
    Si piensas "soy bueno resolviendo problemas" o "soy tímido", eso es tu autoconcepto.
    Se forma desde niño y puede cambiar con la experiencia.

    💡 PREGUNTA PARA REFLEXIONAR:
    ¿Cómo te describirías en tres palabras?
    """)
    marcar_tema_visto(nombre, "Autoconcepto")

def tema_formacion_personal(nombre):
    mostrar_titulo("Formación personal")
    print("""
    📖 ¿QUÉ ES LA FORMACIÓN PERSONAL?
    Es el desarrollo de hábitos, emociones, inteligencia emocional, valores y
    habilidades blandas (comunicación, empatía, resiliencia).

    🔍 EJEMPLO DIDÁCTICO:
    Aprender a manejar el estrés, leer libros de crecimiento, meditar, o
    mejorar tu autoestima.

    💡 ACTIVIDAD SUGERIDA:
    Elige un hábito positivo (leer 10 min al día, ejercicio, gratitud) y practícalo
    por 21 días.
    """)
    marcar_tema_visto(nombre, "Formación personal")

def tema_formacion_profesional(nombre):
    mostrar_titulo("Formación profesional")
    print("""
    📖 ¿QUÉ ES LA FORMACIÓN PROFESIONAL?
    Es la adquisición de conocimientos técnicos y habilidades específicas para
    desempeñarte en un trabajo o carrera.

    🔍 EJEMPLO DIDÁCTICO:
    Aprender Python, manejar Excel, obtener un título universitario, hacer cursos
    de marketing digital o liderazgo.

    💡 CONSEJO:
    Combina formación profesional + personal para ser un profesional íntegro.
    """)
    marcar_tema_visto(nombre, "Formación profesional")

def tema_autorrealizacion(nombre):
    mostrar_titulo("Autorrealización")
    print("""
    📖 ¿QUÉ ES LA AUTORREALIZACIÓN?
    Es alcanzar tu máximo potencial, sentirte pleno/a y vivir con propósito.
    Es la cima del desarrollo según la pirámide de Maslow.

    🔍 EJEMPLO DIDÁCTICO:
    Un artista que crea por pasión, un emprendedor que ayuda con su negocio,
    o alguien que encuentra significado en ayudar a otros.

    💡 REFLEXIÓN:
    ¿Qué actividades te hacen perder la noción del tiempo y te llenan de alegría?
    """)
    marcar_tema_visto(nombre, "Autorrealización")

def tema_autoconceptuacion(nombre):
    mostrar_titulo("Autoconceptuación (profundización)")
    print("""
    📖 ¿EN QUÉ DIFIERE DE AUTOCONCEPTO?
    Autoconceptuación es el proceso activo de construir y reconstruir ese concepto de ti mismo/a.
    Mientras el autoconcepto es la imagen estática, la autoconceptuación es la acción de
    reflexionar, cuestionar y mejorar esa imagen.

    🔍 METÁFORA DIDÁCTICA:
    El autoconcepto es una foto tuya. La autoconceptuación es el acto de posar, elegir el ángulo,
    editar la foto y volver a tomarla cuando cambias.

    💡 EJERCICIO PRÁCTICO:
    Escribe 3 creencias que tienes sobre ti. Luego pregúntate: "¿Son realmente ciertas?
    ¿Me ayudan o limitan? ¿Puedo cambiarlas?"
    """)
    marcar_tema_visto(nombre, "Autoconceptuación")

# Programa principal
def main():
    limpiar_pantalla()
    print("🎯 SISTEMA DIDÁCTICO DE DESARROLLO PERSONAL Y PROFESIONAL 🎯")
    nombre = registro_usuario()
    mostrar_menu_principal(nombre)

if __name__ == "__main__":
    main()