import csv
import os

login_file = "login.csv"
users_file = "usuarios.csv"

def initialize_files():
    # Crear login.csv si no existe
    if not os.path.exists(login_file):
        with open(login_file, "w", newline="", encoding="utf-8") as file:
            login = csv.writer(file)
            #Agrego encabezados
            login.writerow(["email", "password"])
            #Usuario por defecto
            login.writerow(["admin@riwi.com", "1234"])
    
    # Crear usuarios.csv si no existe
    if not os.path.exists(users_file):
        with open(users_file, "w", newline="", encoding="utf-8") as file:
            users = csv.writer(file)
            users.writerow(["name", "lastname", "email"])


#inicio de sesion
def upload_credentials():
    credentials = []
    
    try:
        with open(login_file, "r", newline="", encoding="utf-8") as file:
            read_login = csv.DictReader(file)
            for row in read_login:
                credentials.append(row)
    except FileNotFoundError:
        print("El archivo de login no existe")
    except Exception as e:
        print(f"Error inesperado al leer login.csv: {e}")
    
    return credentials

#pedimos al usuario
def login():
    credentials = upload_credentials()
    
    if not credentials:
        print("Error: no hay credenciales para validar, contacte a soporte")
        return False
    
    attempts = 3
    
    while attempts > 0:
        
        email = input("Ingrese el correo: ").strip()
        password = input("Ingrese la contraseña: ").strip()
        
        access_granted = False
        
        for data in credentials:
            if data["email"] == email and data["password"] == password:
                access_granted = True
                break
        
        if access_granted: 
            print("\nInicio de sesion exitoso\n")
            return True
        else: 
            attempts -= 1
            print(f"\nCredenciales incorrectas. Intentos restantes: {attempts}\n")
            
        
    print("Cerrando programa, demasiados intentos fallidos")
    return False

#cargar usuarios
def load_users():
    users = []
    try:
        with open(users_file, "r", newline="", encoding="utf-8") as file:
            read_users = csv.DictReader(file)
            for row in read_users:
                users.append(row)
    except FileNotFoundError:
        print("Archivo de usuarios no encontrado. Se creará uno nuevo")
    except Exception as e:
        print(f"Error inesperado al leer usuarios.csv: {e}")
    
    return users

#guardar usuarios(Sobreescribirlos)

def save_users(users):
    try: 
        with open(users_file, "w", newline="", encoding="utf-8") as file:
            fieldnames = ["name", "lastname", "email"]
            write_users = csv.DictWriter(file, fieldnames=fieldnames)
            write_users.writeheader()
            write_users.writerows(users)
    except Exception as e:
        print(f"Error al guardar usuarios: {e}")


#crear usuario
def create_user():
    users = load_users()
    
    name = input("Nombre: ").strip()
    lastname = input("Apellido: ").strip()
    email = input("Correo: ").strip()
    
    #validar usuario
    for user in users:
        if user["email"] == email:
            print("Usario ya existe con ese correo")
            return
    
    new_user = {
        "name": name,
        "lastname": lastname,
        "email": email
    }
    
    users.append(new_user)
    save_users(users)
    print("\nUsuario creado correctamente.\n")


#listar usuario
def list_users():
    users = load_users()
    
    if not users:
        print("No hay usuarios registrados")
        return
    
    print("\n------LISTA DE USUARIOS------")
    for user in users:
        print(f"{user['name']} {user['lastname']} - {user['email']}")
    print("-------------------------\n")


#buscar usuario por correo
def search_user_email(search_mail):
    users = load_users()
    for user in users:
        if user["email"] == search_mail:
            return user
    return None


#actuelizar usuario por correo

def update_user():
    users = load_users()
    if not users:
        print("No hay usuarios para actualizar.")
        return

    email = input("Ingrese el correo del usuario a actualizar: ").strip()
    found = False

    for user in users:
        if user["email"] == email:
            print(f"Usuario encontrado: {user['name']} {user['lastname']} - {user['email']}")
            new_name = input("Nuevo nombre o (dejar vacío para mantener): ").strip()
            new_lastname = input("Nuevo apellido o (dejar vacío para mantener): ").strip()
            new_email = input("Nuevo correo o (dejar vacío para mantener): ").strip()

            if new_name:
                user["name"] = new_name
            if new_lastname:
                user["lastname"] = new_lastname
            if new_email:
                # asegurarnos de que el nuevo correo no exista en otro usuario
                existing = False
                for mail in users:
                    if mail["email"] == new_email and mail is not user:
                        existing = True
                        break
                if existing:
                    print("Ya existe otro usuario con ese nuevo correo. No se actualizó el correo.")
                else:
                    user["email"] = new_email

            save_users(users)
            print("Usuario actualizado correctamente.")
            found = True
            break

    if not found:
        print("No se encontró un usuario con ese correo.")

#eliminar usuario
def delete_user():
    users = load_users()
    if not users:
        print("No hay usuarios para eliminar.")
        return

    email = input("Ingrese el correo del usuario a eliminar: ").strip()

    new_list = []   
    found = False 

    for user in users:
        if user["email"] == email:
            found = True  
        else:
            new_list.append(user)

    if found:
        save_users(new_list)
        print("Usuario eliminado correctamente.")
    else:
        print("No se encontró un usuario con ese correo.")

#buscar usuario por correo
def search_user():
    email = input("Ingrese el correo a buscar: ").strip()
    user = search_user_email(email)
    if user:
        print("\n--- USUARIO ENCONTRADO ---")
        print(f"Nombre:   {user['name']}")
        print(f"Apellido: {user['lastname']}")
        print(f"Correo:   {user['email']}")
        print("--------------------------\n")
    else:
        print("No se encontró un usuario con ese correo.")

def show_menu():
    print("===== MENÚ DE USUARIOS =====")
    print("1. Crear usuario")
    print("2. Listar usuarios")
    print("3. Actualizar usuario por correo")
    print("4. Eliminar usuario")
    print("5. Buscar usuario por correo")
    print("6. Salir")

def menu_crud():
    while True:
        show_menu()
        option = input("Elige una opción: ").strip()

        if option == "1":
            create_user()
        elif option == "2":
            list_users()
        elif option == "3":
            update_user()
        elif option == "4":
            delete_user()
        elif option == "5":
            search_user()
        elif option == "6":
            print("Saliendo del sistema. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Intente de nuevo.")