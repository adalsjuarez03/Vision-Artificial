import cv2
import os
from datetime import datetime

def detectar_rostros():
    """
    Sistema de detección de rostros en tiempo real
    Captura imagen, detecta rostros y guarda si encuentra alguno
    """
    
    print("=" * 50)
    print("🎥 SISTEMA DE DETECCIÓN DE ROSTROS")
    print("=" * 50)
    
    # 1. CAPTURAR IMAGEN DESDE CÁMARA
    print("\n📸 Intentando acceder a la cámara...")
    camara = cv2.VideoCapture(0)  # 0 = cámara principal
    
    if not camara.isOpened():
        print("❌ Error: No se puede acceder a la cámara")
        print("   Verifica que:")
        print("   - La cámara esté conectada")
        print("   - Ningún programa esté usando la cámara")
        print("   - Tengas permisos de cámara")
        return
    
    print("✅ Cámara conectada")
    print("📷 Capturando imagen...")
    
    # Capturar frame
    ret, imagen = camara.read()
    camara.release()  # Liberar la cámara inmediatamente
    
    if not ret:
        print("❌ No se pudo capturar la imagen")
        return
    
    print("✅ Imagen capturada correctamente")
    
    # 2. CONVERTIR A ESCALA DE GRISES
    # El algoritmo de detección funciona mejor en escala de grises
    print("\n🎨 Convirtiendo a escala de grises...")
    imagen_gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
    print("✅ Conversión completada")
    
    # 3. CARGAR DETECTOR DE ROSTROS (Haar Cascade)
    print("\n🧠 Cargando algoritmo de detección...")
    ruta_cascade = cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
    detector = cv2.CascadeClassifier(ruta_cascade)
    
    if detector.empty():
        print("❌ Error: No se pudo cargar el clasificador Haar Cascade")
        return
    
    print("✅ Algoritmo cargado correctamente")
    
    # 4. DETECTAR ROSTROS
    print("\n🔍 Buscando rostros en la imagen...")
    rostros = detector.detectMultiScale(
        imagen_gris,
        scaleFactor=1.1,    # Factor de escala (1.1 = reduce 10% cada vez)
        minNeighbors=5,     # Mínimo de vecinos (mayor = más estricto)
        minSize=(30, 30)    # Tamaño mínimo del rostro en píxeles
    )
    
    num_rostros = len(rostros)
    print(f"✅ Análisis completado: {num_rostros} rostro(s) detectado(s)")
    
    # 5. DIBUJAR RECUADROS SOBRE ROSTROS DETECTADOS
    if num_rostros > 0:
        print("\n🎯 Dibujando recuadros sobre rostros...")
        for i, (x, y, ancho, alto) in enumerate(rostros, 1):
            # Dibujar rectángulo verde alrededor del rostro
            cv2.rectangle(
                imagen, 
                (x, y),                    # Esquina superior izquierda
                (x + ancho, y + alto),     # Esquina inferior derecha
                (0, 255, 0),               # Color verde (BGR)
                3                          # Grosor del borde
            )
            
            # Agregar etiqueta de texto
            texto = f'Rostro #{i}'
            cv2.putText(
                imagen, 
                texto,
                (x, y - 10),               # Posición del texto
                cv2.FONT_HERSHEY_SIMPLEX,  # Tipo de fuente
                0.9,                       # Tamaño de fuente
                (0, 255, 0),               # Color verde
                2                          # Grosor del texto
            )
            print(f"   ✓ Rostro #{i}: Posición ({x}, {y}), Tamaño {ancho}x{alto}")
    
    # 6. GUARDAR IMAGEN SI SE DETECTÓ AL MENOS UN ROSTRO
    if num_rostros > 0:
        print("\n💾 Guardando imagen...")
        
        # Crear estructura de carpetas por fecha
        fecha_hoy = datetime.now().strftime("%Y-%m-%d")
        carpeta = os.path.join("detecciones", fecha_hoy)
        
        # Crear carpeta si no existe
        os.makedirs(carpeta, exist_ok=True)
        
        # Generar nombre de archivo con timestamp
        hora = datetime.now().strftime("%H-%M-%S")
        nombre_archivo = os.path.join(carpeta, f"rostro_{hora}.jpg")
        
        # Guardar imagen con rostros marcados
        cv2.imwrite(nombre_archivo, imagen)
        
        # Calcular tamaño del archivo
        tamano_kb = os.path.getsize(nombre_archivo) / 1024
        
        print(f"✅ Imagen guardada exitosamente:")
        print(f"   📁 Ubicación: {nombre_archivo}")
        print(f"   📊 Tamaño: {tamano_kb:.2f} KB")
        print(f"   🖼️  Resolución: {imagen.shape[1]}x{imagen.shape[0]} px")
        
    else:
        print("\nℹ️  No se detectaron rostros - No se guardó imagen")
    
    print("\n" + "=" * 50)
    print("✅ Proceso completado")
    print("=" * 50 + "\n")


# PUNTO DE ENTRADA DEL PROGRAMA
if __name__ == "__main__":
    try:
        detectar_rostros()
    except KeyboardInterrupt:
        print("\n\n⚠️  Programa interrumpido por el usuario")
    except Exception as e:
        print(f"\n❌ Error inesperado: {e}")
        print("   Revisa que OpenCV esté instalado correctamente")