import boto3
import cv2
import os

# 1. Configuração do Cliente Local (MinIO)
s3_local = boto3.client(
    's3',
    endpoint_url='http://localhost:9000',
    aws_access_key_id='admin',
    aws_secret_access_key='password123',
    region_name='us-east-1'
)

BUCKET_NAME = "processamento-ia-local"

def processar_ia_opencv(caminho_imagem):
    try:
        # Garante o bucket
        try: s3_local.create_bucket(Bucket=BUCKET_NAME)
        except: pass

        # 2. Upload para o "S3" Local
        nome_arquivo = os.path.basename(caminho_imagem)
        s3_local.upload_file(caminho_imagem, BUCKET_NAME, nome_arquivo)
        print(f"✅ Imagem {nome_arquivo} enviada para o MinIO.")

        # 3. Download para processamento
        caminho_temp = "temp_ia.jpg"
        s3_local.download_file(BUCKET_NAME, nome_arquivo, caminho_temp)

        # 4. Detecção Facial com OpenCV (Substituindo Rekognition)
        print("🧠 Analisando imagem com OpenCV...")
        
        # Carrega o classificador pré-treinado (já vem no OpenCV)
        face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        
        img = cv2.imread(caminho_temp)
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 4)

        print(f"🎯 Foram encontrados {len(faces)} rostos nesta imagem localmente!")
        
        # Limpeza
        if os.path.exists(caminho_temp): os.remove(caminho_temp)

    except Exception as e:
        print(f"❌ Erro: {e}")

if __name__ == "__main__":
    print("🚀 Iniciando motor de IA Local...")
    caminho = "src/sprint1/imagem_mulher.jpg"
    if os.path.exists(caminho):
        processar_ia_opencv(caminho)
    else:
        print(f"⚠️ Arquivo não encontrado em: {caminho}")