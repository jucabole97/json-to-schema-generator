# JSON to Schema Generator

Este proyecto permite generar un esquema JSON a partir de un archivo JSON de entrada.

## 🚀 Uso

1. Clona este repositorio.
2. Asegúrate de tener **Python 3.8+** instalado.
3. Almacena el archivo json con el que deseas generar el Schema en la carpeta **input/**.
4. Ejecuta el script:

```bash
python schema_generator.py examples/sample.json output/schema.json
```
5. Validar según el OS si usar python o python3.
6. Una vez ejecutado, solicita el nombre del archivo tal cual está en la carpeta **input/**, el título y la descripción del json.
7. Cuando llenes los datos requeridos, el archivo quedará generado en la carpeta **output/**.

## 📌 Prueba

1. Ejecuta el script
2. En el nombre del json utiliza el example.json
3. Nombre y descripción cualquiera
4. Valida el resultado en la carpeta **output/**