import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage

# 1. Carrega as variáveis do arquivo .env silenciosamente
load_dotenv()

def testar_conexao_groq():
    print("Inicializando o Agente de Moderação...")
    
    # 2. Inicializa o modelo. O LangChain pega a chave GROQ_API_KEY do ambiente.
    # Utilizamos o llama-3.1-8b-instant pois versões antigas (como 3.0) foram desativadas.
    llm = ChatGroq(
        model="llama-3.1-8b-instant",
        temperature=0.0 # Respostas precisas e determinísticas
    )

    # 3. Contexto (System) e Pergunta (Human)
    mensagens = [
        SystemMessage(content="Você é um assistente de moderação focado em conteúdo musical. Responda de forma analítica e curta."),
        HumanMessage(content="Analise este comentário: 'Essa música é um lixo, o cantor não tem talento nenhum.' Este comentário viola regras de respeito básico?")
    ]

    print("Analisando comentário...\n")
    
    # 4. Chamamos a IA
    resposta = llm.invoke(mensagens)
    
    print("--- Resultado da Moderação ---")
    print(resposta.content)
    print("------------------------------")

if __name__ == "__main__":
    testar_conexao_groq()
