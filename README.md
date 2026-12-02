# SSA Marine — fichas digitales de repuestos
Prototipo estático en HTML, CSS y JavaScript. No requiere PHP ni base de datos. Datos del Word y fotografías recortadas de las capturas suministradas. Los datos son demostrativos, no referencias verificadas.

## Probar localmente
Abre `index.html` en tu navegador, o ejecuta `python -m http.server 8000` desde esta carpeta y visita `http://localhost:8000`. Cada ficha se abre con `?item=126589` (o el ID correspondiente). La pantalla individual no muestra otros artículos.

## Publicar en GitHub Pages
1. En GitHub crea un repositorio público llamado `repuestos-ssa`.
2. Sube todos los archivos y la carpeta `assets` de este proyecto a la raíz de la rama `main` (no la carpeta contenedora).
3. En Settings > Pages, elige Deploy from a branch, `main`, `/ (root)`, Save.
4. Abre la dirección pública que GitHub Pages te muestre. Prueba las cinco fichas.
5. Abre `etiquetas.html` desde esa dirección. La URL se rellena automáticamente para dominios github.io. Pulsa Generar si hace falta. Descarga o imprime los códigos.

El generador web necesita Internet para cargar la biblioteca QR. Alternativamente instala Python y ejecuta `pip install qrcode[pil]`, luego `python generar_qr.py https://TU-USUARIO.github.io/repuestos-ssa/` reemplazando TU-USUARIO por el real. Obtendrás cinco PNG en la carpeta QR.

No imprimas etiquetas con una URL de ejemplo. Prueba cada código con la cámara de tu teléfono antes de colocarlo físicamente. GitHub Pages público no es adecuado para información confidencial de inventario.

## Mantenimiento
Edita `data.js` para modificar las fichas; conserva IDs únicos y actualiza las imágenes en `assets`. Regenera etiquetas solo si cambia el enlace o ID. Los cambios de datos no requieren cambiar los QR si las rutas permanecen iguales.
