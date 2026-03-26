from fastapi import FastAPI
app = FastAPI()


class Notas:
    def __init__(self, id: int, texto: str):
        self.id = id
        self.texto = texto

bloco_de_notas: list[Notas] = []


@app.post("/notas")
def criar_nota(texto: str):
    id = len(bloco_de_notas) + 1
    nota = Notas(id, texto)
    bloco_de_notas.append(nota)


@app.delete("/notas/{id}")
def apagar_nota(id: int):
    for nota in bloco_de_notas:
        if nota.id == id:
            bloco_de_notas.remove(nota)
            return True
    return False


@app.get("/notas")
def ler_notas():
    return bloco_de_notas


@app.put("/notas/{id}")
def atualizar(id: int , texto: str):
    for nota in bloco_de_notas:
        if nota.id == id:
            nota.texto = texto
            return True
    return False    

#vai percorrer o bloco de notas e quando achar retorna a nota.
@app.get("/notas{id}")
def getbyid(id: int):
    for nota in bloco_de_notas:
        if nota.id == id:
            return nota

