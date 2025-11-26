from fastapi import FastAPI, Form
from fastapi.responses import JSONResponse
import bcrypt

app = FastAPI()   # Cria a aplicação FastAPI. É a "base" do seu servidor.

# "Banco de dados" temporário
usuarios = {}   # Simulação de banco de dados temporário (salva os usuários em memória enquanto o servidor está rodando).


@app.post("/cadastro")    # Cria uma rota HTTP POST no caminho /cadastro (formulário de cadastro vai enviar para cá)
async def cadastro(
    nome: str = Form(...),   # Recebe o campo "nome" enviado pelo formulário HTML 
    email: str = Form(...),  # Recebe o campo "email"
    senha: str = Form(...)   # Recebe o campo "senha"
):

    # Criando hash
    senha_hash = bcrypt.hashpw(senha.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")
    """ Explicação passo a passo:

    senha.encode("utf-8") → transforma a senha em bytes (bcrypt não aceita string normal)

    bcrypt.gensalt() → gera um "sal" aleatório para deixar o hash mais seguro

    bcrypt.hashpw() → cria o hash da senha

    .decode("utf-8") → transforma o hash de bytes de volta para string para poder salvar

    ⚠ Nunca se salva senha em texto puro!
    Por isso usamos hash. """

    usuarios[email] = {
        "nome": nome,
        "email": email,
        "senha": senha_hash
    }

    return {"mensagem": "Usuário cadastrado com sucesso!"}

@app.post("/login")   # Rota onde seu formulário de login vai enviar os dados (email e senha)
async def login(
    email: str = Form(...),   # Recebe o email do formulário
    senha: str = Form(...)    # Recebe a senha digitada
):

    if email not in usuarios:
        return JSONResponse({"erro": "Usuário não encontrado"}, status_code=404)

    usuario = usuarios[email]

    # Validar senha
    senha_certa = bcrypt.checkpw(senha.encode("utf-8"), usuario["senha"].encode("utf-8"))

    if not senha_certa:
        return JSONResponse({"erro": "Senha incorreta"}, status_code=400)

    return {"mensagem": "Login efetuado com sucesso!"}
