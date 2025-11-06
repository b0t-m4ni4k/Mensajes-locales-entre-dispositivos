import subprocess as sp


def holaMundo():
    print("¡Hola, Mundo!")

def conectarAdb():
    sp.run(["adb", "kill-server"])
    sp.run(["adb", "start-server"])

    sp.run(["adb", "reverse", "tcp:8000", "tcp:8000"])

    print("todo bien")

def actualizarMensaje():
        sp.run(["adb", "pull", "/storage/emulated/0/Documents/.mensajesLocales/chat.txt", "/home/idksa_script/Documentos/.mensajesLocales/chat.txt"])

def mandarMensaje(mensaje):
    def enviarMensaje():
        sp.run(["adb", "push", "/home/idksa_script/Documentos/.mensajesLocales/chat.txt", "/storage/emulated/0/Documents/.mensajesLocales/chat.txt"])


    ruta = "/home/idksa_script/Documentos/.mensajesLocales/chat.txt"

    try: 
        with open(ruta, "a", encoding="utf-8") as archivo:
            archivo.write(f"\nLUBUNTU: {mensaje}")

    except Exception as e:
        print(f"error{e}")

    enviarMensaje()
