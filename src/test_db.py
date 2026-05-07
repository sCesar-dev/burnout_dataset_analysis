from sqlalchemy import create_engine
# Cole a URL que deseja testar
url = "postgresql://postgres:xxxx@localhost:5432/student_data"
engine = create_engine(url)
try:
    with engine.connect() as conexao:
        print("✅ CONEXÃO BEM SUCEDIDA! A URL está perfeita.")
except Exception as e:
    print("❌ ALGO DEU ERRADO. Detalhes do erro:")
    print(e)