from rembg import remove
from PIL import Image

# Ruta completa del archivo
input_path = r'leon.jpg'
output_path = 'leon_sin_fondo.png'

# Abrir imagen original
input_image = Image.open(input_path)

# Eliminar fondo
output_image = remove(input_image)

# Guardar y mostrar imagen sin fondo
output_image.save(output_path)
output_image.show()