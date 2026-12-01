from supabase import create_client, client 

# 1. credenciales de conexion (sustituir con las de tu proyecto)
URL = "PEGA_AQUI_tU_PROJECT_URL"
KEY = "PEGA_AQUI_TU_ANON_PUBLIC_KEY"

supabase: client = create:client (URL, KEY)
print("----- SISTEMA DE REGISTRO DE USUARIOS-----")
correo = input ("Ingresa tu correo electronico: ")
contrasena = input("crea una contraseña (minimo de 6 caracteres ): ")

#2. Registro y envio automatico de correo de verificacion
try:
    respuesta = supabase.auth.sign_up({