# Configuraciones base
config_base = {
    "host": "localhost",
    "port": 3306,
    "debug": False
}

config_desarrollo = {
    "debug": True,
    "log_level": "verbose"
}

config_produccion = {
    "host": "192.168.1.10",
    "log_level": "error"
}

# Actividad 1: Fusión de configuraciones con unpacking de diccionarios
print("=" * 60)
print("CONFIGURACIONES DEL SISTEMA")
print("=" * 60)

# Crear configuración para desarrollo usando unpacking con **
config_desarrollo_final = {**config_base, **config_desarrollo}
print("\n📱 Configuración de DESARROLLO:")
print("-" * 40)
for clave, valor in config_desarrollo_final.items():
    print(f"  {clave}: {valor}")

# Crear configuración para producción usando unpacking con **
config_produccion_final = {**config_base, **config_produccion}
print("\n🚀 Configuración de PRODUCCIÓN:")
print("-" * 40)
for clave, valor in config_produccion_final.items():
    print(f"  {clave}: {valor}")

# Actividad 2: Función con parámetros específicos y unpacking
print("\n" + "=" * 60)
print("CONEXIONES CON UNPACKING DE DICCIONARIOS")
print("=" * 60)

# Primera versión de la función con parámetros específicos
def conectar_v1(host, port, debug, log_level="info"):
    """Función de conexión con parámetros específicos"""
    print(f"\n🔌 Conectando a {host}:{port}")
    print(f"   Modo debug: {debug}")
    print(f"   Nivel de log: {log_level}")
    
    if debug:
        print(f"   [DEBUG] Estableciendo conexión con parámetros detallados...")
    
    return f"Conexión establecida con {host}"

print("\n📡 Prueba de conexión con parámetros específicos:")
print("-" * 50)

# Llamar a la función usando unpacking de diccionario
resultado_desarrollo = conectar_v1(**config_desarrollo_final)
resultado_produccion = conectar_v1(**config_produccion_final)

# Actividad 3: Función modificada para aceptar argumentos adicionales con **kwargs
print("\n" + "=" * 60)
print("FUNCIÓN FLEXIBLE CON **KWARGS")
print("=" * 60)

def conectar_v2(**kwargs):
    """
    Función de conexión flexible que acepta cualquier parámetro
    usando **kwargs para capturar argumentos adicionales
    """
    print("\n📡 Parámetros de conexión recibidos:")
    print("-" * 40)
    
    # Unpacking de kwargs para mostrar todos los parámetros
    for clave, valor in kwargs.items():
        print(f"   {clave}: {valor}")
    
    # Valores por defecto si no se proporcionan
    host = kwargs.get('host', 'localhost')
    port = kwargs.get('port', 3306)
    debug = kwargs.get('debug', False)
    log_level = kwargs.get('log_level', 'info')
    timeout = kwargs.get('timeout', 30)  # Parámetro adicional
    
    print(f"\n🔌 Conectando a {host}:{port}")
    print(f"   Modo debug: {debug}")
    print(f"   Nivel de log: {log_level}")
    print(f"   Timeout: {timeout} segundos")
    
    # Parámetros extra que no estaban en la configuración original
    if 'ssl' in kwargs:
        print(f"   SSL: {kwargs['ssl']}")
    if 'max_connections' in kwargs:
        print(f"   Max conexiones: {kwargs['max_connections']}")
    
    return f"Conexión establecida exitosamente"

print("\n📡 Conexión con configuración de DESARROLLO (usando **kwargs):")
resultado_flexible_desarrollo = conectar_v2(**config_desarrollo_final)

print("\n📡 Conexión con configuración de PRODUCCIÓN (usando **kwargs):")
resultado_flexible_produccion = conectar_v2(**config_produccion_final)

# Demostración de flexibilidad con parámetros adicionales
print("\n" + "=" * 60)
print("DEMOSTRACIÓN DE FLEXIBILIDAD CON **KWARGS")
print("=" * 60)

# Configuración personalizada con parámetros adicionales
config_personalizada = {
    **config_base,
    "host": "db.ejemplo.com",
    "port": 5432,
    "debug": True,
    "log_level": "debug",
    "timeout": 60,
    "ssl": True,
    "max_connections": 100,
    "database": "mi_app_db",
    "user": "admin"
}

print("\n Configuración personalizada:")
print("-" * 40)
for clave, valor in config_personalizada.items():
    print(f"   {clave}: {valor}")

print("\n📡 Conexión con configuración personalizada:")
resultado_personalizado = conectar_v2(**config_personalizada)

# Ejemplo adicional: fusión de múltiples configuraciones
print("\n" + "=" * 60)
print("FUSIÓN DE MÚLTIPLES CONFIGURACIONES")
print("=" * 60)

config_seguridad = {
    "ssl": True,
    "auth": "token",
    "encryption": "AES-256"
}

# Fusión de tres configuraciones usando unpacking múltiple
config_completa = {**config_base, **config_desarrollo, **config_seguridad}
print("\n Configuración completa (Base + Desarrollo + Seguridad):")
print("-" * 40)
for clave, valor in config_completa.items():
    print(f"   {clave}: {valor}")

print("\n📡 Conexión con configuración completa:")
conectar_v2(**config_completa) 