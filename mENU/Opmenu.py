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


# -------------------- SISTEMA --------------------
f = F()
CLIENTES_FILE = "clientes.csv"
PEDIDOS_FILE = "pedidos.csv"


def registrar_cliente():
    nombre = input("Nombre: ")
    apellido = input("Apellido: ")
    telefono = input("Teléfono: ")

    try:
        lines = open(CLIENTES_FILE).readlines()
        last_id = len(lines)
        with open(CLIENTES_FILE, "a", encoding="utf-8") as cli:
            cli.write(f"{last_id},{nombre},{apellido},{telefono},1\n")
    except FileNotFoundError:
        clientes = [{"nombre": nombre, "apellido": apellido, "telefono": telefono}]
        f.write(CLIENTES_FILE, clientes)
    print(" Cliente registrado.")


def listar_clientes():
    print("\n--- CLIENTES ---")
    f.read(CLIENTES_FILE)


def eliminar_cliente():
    listar_clientes()
    cid = input("Ingrese el ID del cliente a eliminar: ")
    f.delete(CLIENTES_FILE, cid)
    print(" Cliente eliminado (lógico).")


def registrar_pedido():
    listar_clientes()
    cid = input("Ingrese el ID del cliente: ")
    producto = input("Producto: ")
    precio = input("Precio: ")
    cantidad = input("Cantidad: ")

    try:
        lines = open(PEDIDOS_FILE).readlines()
        last_id = len(lines)
        with open(PEDIDOS_FILE, "a", encoding="utf-8") as ped:
            ped.write(f"{last_id},{cid},{producto},{precio},{cantidad},1\n")
    except FileNotFoundError:
        pedidos = [{"id_cliente": cid, "producto": producto, "precio": precio, "cantidad": cantidad}]
        f.write(PEDIDOS_FILE, pedidos)
    print(" Pedido registrado.")


def listar_pedidos_cliente():
    cid = input("Ingrese el ID del cliente: ")
    print("\n--- PEDIDOS DEL CLIENTE ---")
    with open(PEDIDOS_FILE, "r", encoding="utf-8") as file:
        for i, line in enumerate(file):
            if i == 0:
                continue
            arr = line.strip().split(",")
            if arr[1] == cid and arr[-1] == "1":
                print(line.strip())


def guardar_venta():
    listar_clientes()
    cid = input("Ingrese el ID del cliente: ")
    producto = input("Producto: ")
    precio = input("Precio: ")
    cantidad = input("Cantidad: ")

    try:
        lines = open(PEDIDOS_FILE).readlines()
        last_id = len(lines)
        with open(PEDIDOS_FILE, "a", encoding="utf-8") as ped:
            ped.write(f"{last_id},{cid},{producto},{precio},{cantidad},1\n")
    except FileNotFoundError:
        pedidos = [{"id_cliente": cid, "producto": producto, "precio": precio, "cantidad": cantidad}]
        f.write(PEDIDOS_FILE, pedidos)
    print(" Venta registrada.")


def listar_ventas_cliente():
    nombre = input("Ingrese el nombre del cliente: ")
    cliente = f.sequential_search_file(CLIENTES_FILE, nombre, "nombre")
    if cliente == -1:
        print(" Cliente no encontrado.")
        return

    cid = cliente[0]
    total = 0
    print(f"\n--- VENTAS DEL CLIENTE {nombre} ---")
    with open(PEDIDOS_FILE, "r", encoding="utf-8") as file:
        for i, line in enumerate(file):
            if i == 0:
                continue
            arr = line.strip().split(",")
            if arr[1] == cid and arr[-1] == "1":
                producto, precio, cantidad = arr[2], float(arr[3]), int(arr[4])
                subtotal = precio * cantidad
                total += subtotal
                print(f"{producto} - ${precio} x {cantidad} = {subtotal}")
    print(f"TOTAL: {total}")


# -------------------- MENÚ --------------------
def menu():
    while True:
        print("\n--- MENÚ ---")
        print("1. Registrar cliente")
        print("2. Listar clientes")
        print("3. Eliminar cliente")
        print("4. Registrar pedido")
        print("5. Listar pedidos de un cliente")
        print("6. Guardar venta")
        print("7. Listar ventas por cliente")
        print("8. Salir")

        op = input("Seleccione una opción: ")
        if op == "1": registrar_cliente()
        elif op == "2": listar_clientes()
        elif op == "3": eliminar_cliente()
        elif op == "4": registrar_pedido()
        elif op == "5": listar_pedidos_cliente()
        elif op == "6": guardar_venta()
        elif op == "7": listar_ventas_cliente()
        elif op == "8":
            print(" Saliendo...")
            break
        else:
            print(" Opción inválida.")


if __name__ == "__main__":
    menu()
