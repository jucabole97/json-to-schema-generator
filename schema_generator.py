import json
import os

def is_empty(value):
    """Determina si un valor está vacío o no"""
    if value is None:
        return True
    if isinstance(value, str) and value.strip() == "":
        return True
    if isinstance(value, (list, dict)) and len(value) == 0:
        return True
    return False

def infer_schema(value):
    """Detecta el tipo de dato y construye esquema recursivo"""
    if isinstance(value, str):
        schema = {"type": "string"}
        if not is_empty(value):
            schema["minLength"] = 1
        return schema
    elif isinstance(value, bool):
        return {"type": "boolean"}
    elif isinstance(value, int):
        return {"type": "integer"}
    elif isinstance(value, float):
        return {"type": "number"}
    elif isinstance(value, list):
        if len(value) > 0:
            # Tomamos el primer elemento como referencia
            return {
                "type": "array",
                "items": infer_schema(value[0])
            }
        else:
            return {"type": "array", "items": {}}
    elif isinstance(value, dict):
        props = {}
        required = []
        for k, v in value.items():
            props[k] = infer_schema(v)
            if not is_empty(v):  # si no está vacío → requerido
                required.append(k)

        schema_obj = {"type": "object", "properties": props}
        if required:
            schema_obj["required"] = required
        return schema_obj
    else:
        return {"type": "null"}

def generate_schema(file_name, title=None, description=None):
    input_path = os.path.join("input", file_name)

    # Cargar JSON de entrada
    with open(input_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Esquema base
    schema = {}

    if title:
        schema["title"] = title
    if description:
        schema["description"] = description
    
    schema["type"] = "object"
    schema["properties"] = {}

    if isinstance(data, dict):
        schema["properties"] = {k: infer_schema(v) for k, v in data.items()}
        # Generar lista required en raíz
        schema["required"] = [k for k, v in data.items() if not is_empty(v)]

    # Crear carpeta output si no existe
    os.makedirs("output", exist_ok=True)

    # Extraer nombre del archivo de entrada
    base_name = os.path.splitext(file_name)[0]
    output_name = f"json-schema-{base_name}.json"

    # Guardar schema
    output_path = os.path.join("output", output_name)
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(schema, f, indent=4, ensure_ascii=False)

    print(f"✅ Schema generado en: {output_path}")

if __name__ == "__main__":
    print("=== Generador de JSON Schema ===")

    file_name = input("📂 Ingresa el nombre del archivo (ej: example.json): ").strip()
    title = input("📌 Título del schema: ").strip()
    description = input("📖 Descripción del schema: ").strip()

    generate_schema(
        file_name,
        title if title else None,
        description if description else None
    )