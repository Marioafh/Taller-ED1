class F:
    def sequential_search_file(self, filename, value, param):
        index_param = -1
        with open(filename, "r", encoding="utf-8") as file:
            for i, line in enumerate(file):
                arr = line.strip().split(",")
                if i == 0:  # encabezados
                    try:
                        index_param = arr.index(param)
                    except Exception:
                        return "No encontré la columna " + param
                elif arr[index_param] == value:
                    return arr
        return -1

    def read(self, filename):
        with open(filename, "r", encoding="utf-8") as f:
            for linea in f:
                print(linea.strip())

    def write(self, filename, dictionary):
        enable = 1
        id = 1
        with open(filename, "w", encoding="utf-8") as f:
            labels = list(dictionary[0].keys())
            f.write("id,")
            for label in labels:
                f.write(label + ",")
            f.write("status\n")
            for a in dictionary:
                f.write(str(id) + ",")
                for d in a.values():
                    f.write(d + ",")
                id += 1
                f.write(str(enable) + "\n")

    def delete(self, filename, id):
        with open(filename, "r", encoding="utf-8") as f:
            lines = f.readlines()

        newList = []
        for l in lines:
            arr = l.strip().split(",")
            if arr[0] == str(id):
                arr[-1] = "0"  # status = 0
                l = ",".join(arr) + "\n"
            newList.append(l)
        self.write_array(filename, newList)

    def write_array(self, filename, list):
        with open(filename, "w", encoding="utf-8") as f:
            for l in list:
                f.write(l)        



f = F()
LIBROS_FILE = "libros.csv"
USUARIO_FILE = "usuarios.csv"
PRESTAMO_FILE = "prestamos.csv"
TOTAL_FILE = "total_prestamos.csv"

# Agregar un usuario
def registrar_cliente():
    nombre = input("Nombre: ")
    email = input("email: ")
    

    try:
        lines = open(USUARIO_FILE).readlines()
        last_id = len(lines)
        with open(USUARIO_FILE, "a", encoding="utf-8") as cli:
            cli.write(f"{last_id},{nombre},{email},,1\n")
    except FileNotFoundError:
        usuarios = [{"nombre": nombre, "email": email}]
        f.write(USUARIO_FILE, usuarios)
    print(" Usuario registrado.")


def ordenar_libro():
       libros = [LIBROS_FILE]
       si = libros[0]        
       print("\n--- LIBROS ---")
       f.read(LIBROS_FILE)
       print  (si)


def listar_prestamo_cliente():
    nombre = input("Ingrese el nombre del cliente: ")
    cliente = f.sequential_search_file(USUARIO_FILE, nombre, "nombre")
    if cliente == -1:
        print(" Cliente no encontrado.")
        return

    cid = cliente[0]
    
    print(f"\n--- PRESTAMOS DEL CLIENTE {nombre} ---")
    with open(PRESTAMO_FILE, "r", encoding="utf-8") as file:
        for i, line in enumerate(file):
            if i == 0:
                continue
            arr = line.strip().split(",")
            if arr[1] == cid and arr[0] == "1":
                print(line.strip())
                





def menu():
    while True:
        print("\n--- MENÚ ---")
        print("1. Ver libros ordenados por año de publicación")
        print("2. Agregar un nuevo usuario")
        print("3. Calcular total de préstamos por libro")
        print("4. Ver usuarios que han realizado préstamos.")
        print("5. Salir")
        

        op = input("Seleccione una opción: ")
        if op == "1": ordenar_libro()
        elif op == "2": registrar_cliente()
        elif op == "3": ()
        elif op == "4": listar_prestamo_cliente()
        elif op == "5": 
            print("Saliendo")
            break
        else:
            print(" Opción inválida.")


if __name__ == "__main__":
    menu()