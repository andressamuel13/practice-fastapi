from fastapi import FastAPI, Body

app = FastAPI()

personas = []
contador_id = 0

@app.post("/crear")
async def crear_persona(nombre: str = Body(...)):
    global contador_id

    if nombre.strip() == "":
        return {"error": "El nombre no puede estar vacío."}
    
    persona = {
        "id": contador_id,
        "nombre": nombre
    }

    personas.append(persona)
    contador_id += 1
    return {
        "mensaje": "Persona creada exitosamente",
        "persona": persona
    }

@app.get("/")
async def leer_ruta():
    if not personas:
        return {"mensaje": "No hay ninguna persona creada",}
    
    return {
        "persona": personas,
        "id_persona": contador_id
    }


@app.get("/id")
# async def leer_id():
#     if persona_guardada is None:
#         return {"mensaje": "No hay ninguna persona creada"}
#     return {"id_persona": persona_id}
async def obtener_persona(persona_id: int):
    for persona in personas:
        if persona["id"] == persona_id:
            return persona
    return {"error": "Persona no encontrada"}

@app.delete("/eliminar")
async def eliminar_persona(persona_id: int ):
    for persona in personas:
        if persona["id"] == persona_id:
            personas.remove(persona)
            return {"mensaje": "Persona eliminada exitosamente"}
    return {"error": "Persona no encontrada"}