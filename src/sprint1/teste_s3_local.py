import sys
import os

import boto3
from botocore.exceptions import NoCredentialsError

# Configurações do seu "S3 Local" (MinIO)
# Na AWS, você não precisava do endpoint_url, mas aqui ele é essencial!
s3_local = boto3.client(
    's3',
    endpoint_url='http://localhost:9000',
    aws_access_key_id='admin',
    aws_secret_access_key='password123',
    region_name='us-east-1'
)

def testar_conexao():
    try:
        # 1. Criar um bucket (igualzinho no S3 real)
        bucket_nome = "meu-primeiro-bucket-local"
        s3_local.create_bucket(Bucket=bucket_nome)
        print(f"✅ Bucket '{bucket_nome}' criado com sucesso no MinIO!")

        # 2. Listar buckets para confirmar
        response = s3_local.list_buckets()
        print("📂 Seus buckets locais:")
        for bucket in response['Buckets']:
            print(f"  - {bucket['Name']}")

    except Exception as e:
        print(f"❌ Erro ao conectar: {e}")

if __name__ == "__main__":
    testar_conexao()