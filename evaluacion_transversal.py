def registro_libros()
  def agregar_libro(titulo, copias, periodo):
    while True:
      try:
        titulo = input("ingrese el titulo del libro: ")
        copias = int("ingrese las copias del libro: ")
        periodo = input("ingrese el periodo de prestamo del libro")

        if copias < 0:
          print("las copias no pueden ser negativas")
        elif titulo:
          print("titulo añadido")
        elif periodo < 0:
          print("el periodo del prestamo debe ser mañor a 0")
        else:
          print("libro añadido")
          return
      except ValueError:
        print("el libro no se pudo registrar, verifique de nuevo")

      def buscar_libro():
        while True:
          busqueda = input("ingrese el titulo del libro: ")

          if busqueda == titulo:
            print(f"hay disponible {copias}")
          elif copias == 0:
            print("no hay copias disponibles")

      def eliminar_libro():
        while true:
          eliminar = input("ingrese el nombre del titulo a eliminar")
          if eliminar == titulo:
            print("se ha eliminado correctamente")
        
        

def Main():
  while True:
    print("1. Agregar libro")
    print("2. Buscar libro")
    print("3. Eliminar libro")
    print("4. actualizar disponibilidad")
    print("5. mostrar libros")
    print("6. Salir")

    opcion = int(input("elija su opcion: "))

    if opcion == "1":
      agregar_libro()
      
    if opcion == "2":
      buscar_libro()

    if opcion == "3":
      eliminar_libro()
      
      
      

    except ValueError:
print("ingrese un valor numerico correcto")
  