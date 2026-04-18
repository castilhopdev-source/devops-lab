# DevOps Lab 🚀

Projeto prático de estudos de DevOps, construindo uma infraestrutura
moderna do zero.

## Stack

- **API**: Python + FastAPI
- **Banco**: PostgreSQL 15
- **Container**: Docker + Docker Compose
- **CI/CD**: GitHub Actions (em breve)
- **Orquestração**: Kubernetes (em breve)

## Como rodar localmente

### Pré-requisitos

- Docker
- Docker Compose

### Subindo o ambiente

```bash
# Clonar o repositório
git clone https://github.com/seu-usuario/devops-lab.git
cd devops-lab

# Subir os serviços
docker compose up --build
```

### Endpoints disponíveis

| Endpoint | Descrição |
|----------|-----------|
| `GET /` | Rota raiz |
| `GET /health` | Healthcheck com status do banco |
| `GET /info` | Informações da aplicação |
| `GET /docs` | Documentação automática (Swagger) |

## Estrutura do projeto

```
devops-lab/
├── app/
│   ├── main.py            # Aplicação FastAPI
│   └── requirements.txt   # Dependências Python
├── Dockerfile             # Build da imagem
├── docker-compose.yml     # Orquestração local
└── README.md
```
