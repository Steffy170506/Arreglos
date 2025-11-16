def mostrar_menu():
    "Muestra el menú principal del programa"
    print("\n" + "=" * 50)
    print("       FESTIVAL DE MÚSICA - PLAYLIST")
    print("=" * 50)
    print("1. Agregar canciones")
    print("2. Ver reportes")
    print("3. Buscar canciones")
    print("4. Playlist recomendada")
    print("5. Salir")
    print("=" * 50)

def registrar_canciones(nombres, artistas, duraciones, popularidades):
    """Registra nuevas canciones en las listas"""
    try:
        cantidad = int(input("¿Cuántas canciones desea agregar? "))
        if cantidad <= 0:
            print("Por favor ingrese un número mayor a 0.")
            return
        
        for i in range(cantidad):
            print(f"\n--- Canción {i+1} ---")
            nombre = input("Nombre: ")
            artista = input("Artista: ")
            
            try:
                duracion = float(input("Duración en minutos: "))
                if duracion <= 0:
                    print("La duración debe ser mayor a 0. Se asignará 1 minuto.")
                    duracion = 1.0
            except ValueError:
                print("Duración inválida. Se asignará 1 minuto.")
                duracion = 1.0
            
            try:
                popularidad = int(input("Popularidad (1-100): "))
                if popularidad < 1:
                    popularidad = 1
                elif popularidad > 100:
                    popularidad = 100
            except ValueError:
                print("Popularidad inválida. Se asignará 50.")
                popularidad = 50
            
            nombres.append(nombre)
            artistas.append(artista)
            duraciones.append(duracion)
            popularidades.append(popularidad)
        
        print(f"\n¡Se agregaron {cantidad} canciones exitosamente!")
        
    except ValueError:
        print("Por favor ingrese un número válido.")

def generar_reportes(nombres, artistas, duraciones, popularidades):
    """Genera y muestra los reportes de la playlist"""
    if not nombres:
        print("No hay canciones registradas.")
        return
    
    print("\n" + "=" * 50)
    print("           REPORTES DE LA PLAYLIST")
    print("=" * 50)
    
    total_canciones = len(nombres)
    print(f"Total de canciones: {total_canciones}")
    
    duracion_total = sum(duraciones)
    horas = int(duracion_total // 60)
    minutos = duracion_total % 60
    print(f"Duración total: {duracion_total:.2f} minutos ({horas}h {minutos:.0f}m)")
    
    if popularidades:
        max_popularidad = max(popularidades)
        idx_max = popularidades.index(max_popularidad)
        print(f"Canción más popular: '{nombres[idx_max]}' de {artistas[idx_max]} ({max_popularidad})")

        min_popularidad = min(popularidades)
        idx_min = popularidades.index(min_popularidad)
        print(f"Canción menos popular: '{nombres[idx_min]}' de {artistas[idx_min]} ({min_popularidad})")

        promedio_popularidad = sum(popularidades) / len(popularidades)
        print(f"Promedio de popularidad: {promedio_popularidad:.2f}")
    
    print("=" * 50)

def buscar_canciones(nombres, artistas, duraciones, popularidades):
    "Permite buscar canciones por artista o rango de popularidad"
    if not nombres:
        print("No hay canciones registradas.")
        return
    
    print("\n--- BUSCAR CANCIONES ---")
    print("1. Buscar por artista")
    print("2. Buscar por rango de popularidad")
    
    try:
        opcion = int(input("Seleccione una opción: "))
        
        if opcion == 1:
            artista_buscar = input("Ingrese el nombre del artista: ").lower()
            encontradas = []
            
            for i in range(len(nombres)):
                if artistas[i].lower() == artista_buscar:
                    encontradas.append(i)
            
            if encontradas:
                print(f"\nCanciones de {artista_buscar.title()}:")
                for idx in encontradas:
                    print(f"  - '{nombres[idx]}' ({duraciones[idx]} min) - Popularidad: {popularidades[idx]}")
            else:
                print(f"No se encontraron canciones del artista '{artista_buscar}'")
                
        elif opcion == 2:
            try:
                min_pop = int(input("Popularidad mínima (1-100): "))
                max_pop = int(input("Popularidad máxima (1-100): "))
                
                if min_pop < 1: min_pop = 1
                if max_pop > 100: max_pop = 100
                if min_pop > max_pop:
                    min_pop, max_pop = max_pop, min_pop
                
                encontradas = []
                for i in range(len(nombres)):
                    if min_pop <= popularidades[i] <= max_pop:
                        encontradas.append(i)
                
                if encontradas:
                    print(f"\nCanciones con popularidad entre {min_pop} y {max_pop}:")
                    for idx in encontradas:
                        print(f"  - '{nombres[idx]}' de {artistas[idx]} ({duraciones[idx]} min) - Popularidad: {popularidades[idx]}")
                else:
                    print(f"No se encontraron canciones en el rango de popularidad {min_pop}-{max_pop}")
                    
            except ValueError:
                print("Por favor ingrese números válidos para el rango.")
        else:
            print("Opción no válida.")
            
    except ValueError:
        print("Por favor ingrese una opción válida.")

def playlist_recomendada(nombres, artistas, duraciones, popularidades):
    "Genera una playlist con canciones de popularidad superior al promedio"
    if not nombres:
        print("No hay canciones registradas.")
        return
    
    promedio = sum(popularidades) / len(popularidades)
    recomendadas = []
    
    for i in range(len(nombres)):
        if popularidades[i] > promedio:
            recomendadas.append(i)
    
    if recomendadas:
        print(f"\n--- PLAYLIST RECOMENDADA (Popularidad > {promedio:.2f}) ---")
        duracion_total = 0
        for idx in recomendadas:
            print(f"  - '{nombres[idx]}' de {artistas[idx]} ({duraciones[idx]} min) - Popularidad: {popularidades[idx]}")
            duracion_total += duraciones[idx]
        
        print(f"\nTotal de canciones recomendadas: {len(recomendadas)}")
        print(f"Duración total: {duracion_total:.2f} minutos")
    else:
        print("No hay canciones con popularidad superior al promedio.")

def main():
    """Función principal del programa"""
    
    nombres = []
    artistas = []
    duraciones = []
    popularidades = []
    
    print("Bienvenido al Sistema de Playlist del Festival de Música")
    
    while True:
        mostrar_menu()
        
        try:
            opcion = int(input("Seleccione una opción: "))
            
            if opcion == 1:
                registrar_canciones(nombres, artistas, duraciones, popularidades)
            elif opcion == 2:
                generar_reportes(nombres, artistas, duraciones, popularidades)
            elif opcion == 3:
                buscar_canciones(nombres, artistas, duraciones, popularidades)
            elif opcion == 4:
                playlist_recomendada(nombres, artistas, duraciones, popularidades)
            elif opcion == 5:
                print("\n¡Gracias por usar el sistema! ¡Que tengas un buen festival!")
                break
            else:
                print("Opción no válida. Por favor seleccione 1-5.")
                
        except ValueError:
            print("Por favor ingrese un número válido.")

if __name__ == "__main__":
    main()