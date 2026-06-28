import os
import json
from google import genai
from dotenv import load_dotenv

#1 carrega as variáveis escondidas no arquivo .env
load_dotenv()
CHAVE_API = os.getenv("GEMINI_API_KEY");

# 2 inicia o "Cliente" da biblioteca do Google
cliente = genai.Client(api_key=CHAVE_API)

#3 A mensagem do usuário (Test mensagem do whatsapp)
mensagem_do_usuario = "81,96 academia hoje" \
"";

#4 engenharria de prompt: regras para a IA
instrucoes_para_ia = f"""
Você é um assistente financeiro. 
O usuário enviou a seguinte mensagem: "{mensagem_do_usuario}"
Sua tarefa é extrair os dados financeiros dessa mensagem e responder APENAS com um formato JSON, sem mais nenhum texto antes ou depois.
As chaves do JSON devem ser obrigatoriamente estas:
- "valor" (número decimal, ex: 15.00)
- "categoria" (texto, escolha a que mais faz sentido entre: "Alimentação", "Transporte", "Lazer", "Casa", "Outros")
- "descricao" (texto curto, ex: "ifood")
- "data" (texto: escreva apenas "ontem", "hoje", ou uma data)
"""

print(f"Enviando para a IA: '{mensagem_do_usuario}'...")

#5 enviado as instruções e esperar a ia pensar

resposta = cliente.models.generate_content(model='gemini-2.5-flash', contents = instrucoes_para_ia)

#6 converter o text que a IA mandou de volta para um dicionário do python

texto_limpo = resposta.text.replace("```json", "").replace("```", "").strip()
dados_estruturados = json.loads(texto_limpo)

#8 imprimindo o resultado final!

print("\n--- Resultado Final (Pronto para o Banco de Dados) ---")
print(f"💰 Valor: R${dados_estruturados['valor']}");
print(f"🏷️ Categoria: {dados_estruturados['categoria']}");
print(f"📝 Descrição: {dados_estruturados['descricao']}");
print(f"📅 Data: {dados_estruturados['data']}")