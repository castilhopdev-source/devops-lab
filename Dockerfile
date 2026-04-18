# =====================================================
# STAGE 1 — Base
# =====================================================

# Imagem base oficial do Python
# "slim" = versão enxuta, sem pacotes desnecessários
FROM python:3.11-slim

# Boa prática: definir onde vamos trabalhar dentro do container
WORKDIR /app

# =====================================================
# STAGE 2 — Dependências
# =====================================================

# Copia PRIMEIRO só o requirements (motivo explicado abaixo)
COPY app/requirements.txt .

# Instala as dependências
RUN pip install --no-cache-dir -r requirements.txt

# =====================================================
# STAGE 3 — Código
# =====================================================

# Agora copia o código da aplicação
COPY app/ .

# Porta que a aplicação usa (documentação — não abre a porta sozinho)
EXPOSE 8000

# Variável de ambiente padrão
ENV ENVIRONMENT=container

# Comando que roda quando o container inicia
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]