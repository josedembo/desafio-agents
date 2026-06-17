# Resolução do desafio Python Agent Challenge

Este repositório contem as implementações e lógicas de resolução do desafio [Python Agent Challenge](https://github.com/igortce/python-agent-challenge)

A implementação utliza llmaIndex como framwork, para utilzação de alguns serviços necessário e automaizados. como a busca do base de conhecimento da aplicação(KB_URL).
A aplicação consiste em 3 Etapas:

- Busca contexto na base conhecimento
    Nesta fase uma tool(function) busca a base, transforma em documento e criar chunks(nodes), posteiormente os chunks são indexados localmente (Opcional). Essa fase possui dois caminhos:
        - utilizando Embeddings, para isso é necessário trabalhar com duas variáveis de ambientes `GOOGLE_API_KEY` para o modelo de embeddings e setar `USE_ENBEDDINGS=true`  
        - Não utilizando Embeddings, ou seja, não indexar localmente os documentos. Neste caso todos os chunks são enviados para a LLM
- Fornecer  contexto na LLM para obter resposta
    Esta fase tem como entrada o Prompt já customizado com a pergunta e o contexto(customizado)
- Restornar a resposta para o usuário
    Fase final, recebe a resposta com as fontes,  e retorna para o usuário


## Pré-requisitos

### Variaveis de ambiente
---
crie um arquivo `.env` na raiz do repositório e adicone as seguintes variaveis de ambiente:

- Variaveis de ambiente
    - KB_URL
    - LLM_PROVIDER
    - LLM_MODEL
    - LLM_API_KEY 
    - LLM_BASE_URL
    - USE_ENBEDDINGS (Opcional)
    - GOOGLE_API_KEY (Opcional)


### Execução local sem docker
---

- É necessario ter o python na versão 3.12 ou maior e os pacotes utlizados no projeto. Os pacotes utilizados no projeto podem ser visualizados [aqui](/requirements.txt)



- com python instalado, vá para o root do projeto e rode o comando `pip install -r requirements.txt`

### Execução com docker/make
---

- [Docker](https://docs.docker.com/get-docker/) e [Docker Compose](https://docs.docker.com/compose/install/) instaladose opcionalmente o make

comandos de execução com docker:
```bash
# Subir os containers
docker compose up --build

# Em background
docker compose up --build -d

# Parar e remover os containers
docker compose down
```



comandos de execução com make:
```bash
# Subir os containers
make up

# Testes minimos
make  test

# Parar e remover os containers
docker  down
```



## Acessando e testando

| Recurso | URL |
|---|---|
| API | http://localhost:8000 |
| Docs (Swagger) | http://localhost:8000/docs |
| Docs (ReDoc) | http://localhost:8000/redoc |
 
## Comandos úteis

```bash
# Ver logs
docker compose logs -f api

# Acessar o container
docker compose exec api bash

# Rebuild após mudanças no Dockerfile ou requirements
docker compose up --build
```