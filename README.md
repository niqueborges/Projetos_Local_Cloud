Projetos_Local_Cloud

# 🚀 Projeto CompassUol: Migração Cloud-to-Local

Este repositório é uma evolução dos projetos desenvolvidos no Programa de Bolsas Compass UOL (Machine Learning para AWS). O diferencial aqui é a **independência de nuvem**: transformei aplicações "AWS Native" em aplicações que rodam localmente via Docker.

## 🛠️ Tecnologias de Migração
Para cada serviço da AWS, implementei uma alternativa local profissional:

| Serviço AWS ☁️ | Alternativa Local 💻 | Status |
| :--- | :--- | :--- |
| **Amazon S3** | **MinIO** (via Docker) | ✅ Implementado |
| **Amazon Rekognition** | **OpenCV** (IA Local) | ✅ Implementado |
| **DynamoDB** | **MongoDB** (via Docker) | ✅ Implementado |
| **AWS Lex** | Lógica Python Nativa | 🕒 Em breve |

## 🏗️ Infraestrutura Local
Utilizo **Docker Compose** para orquestrar os containers, garantindo que o ambiente seja idêntico em qualquer máquina.

### Como rodar:
1. Tenha o Docker instalado.
2. Na raiz do projeto, execute: `docker-compose up -d`
3. Acesse o MinIO em: `http://localhost:9001` (admin/password123)

## 🧠 Aprendizados de Visão Computacional
Diferente do Rekognition, onde apenas consumimos uma API, aqui implementamos o motor de inferência local usando **OpenCV**, permitindo o processamento de imagens sem custo e sem latência de rede.

Projetos_Local_Cloud/
├── venv/               
├── docker-compose.yml  
├── requirements.txt    
└── src/                
    ├── sprint1/
    └── sprint2/

