from funtions import initialize_files
from funtions import login
from funtions import menu_crud

def main():
    initialize_files()  # crea los CSV si no existen

    print("===== SISTEMA DE LOGIN =====")
    if login():
        menu_crud()
    else:
        # si falla el login, simplemente terminamos
        pass


if __name__ == "__main__":
    main()