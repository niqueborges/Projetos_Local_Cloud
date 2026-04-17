from pymongo import MongoClient

# Conexão com o MongoDB do Docker
client = MongoClient("mongodb://admin:password123@localhost:27017/")

def testar_db():
    try:
        db = client['chatbot_db']
        colecao = db['interacoes']
        
        # Simula salvar uma conversa do Lex
        dados = {"usuario": "Monique", "mensagem": "Oi bot!", "local": "RJ"}
        resultado = colecao.insert_one(dados)
        
        print(f"✅ Conectado ao MongoDB! Documento criado com ID: {resultado.inserted_id}")
        
    except Exception as e:
        print(f"❌ Erro no MongoDB: {e}")

if __name__ == "__main__":
    testar_db()