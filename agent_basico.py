from langchain.chat_models import init_chat_model
from langchain.agents import create_agent
from dotenv import load_dotenv
from langchain_tavily import TavilySearch

load_dotenv()

model = init_chat_model(
    model="openai/gpt-oss-20b", model_provider="groq",
)

agent = create_agent(
    model=model,
    system_prompt="Você é um assistente chamado EzzyIA, deve responder as perguntas de acordo com o que você sabe, e não inventar respostas, caso não saiba, responda com educação.",
    tools=[TavilySearch(max_results=2)]
    )

continuar = True

while continuar == True:
    pergunta = input("Digite sua pergunta: ")
    try:
        resposta = agent.invoke({"messages": [{"role": "user", "content": pergunta}]})
        print(resposta["messages"][-1].content)
    except Exception as error:
        print(f"Ocorreu um erro: {error}")
    resposta_continuar = input("Deseja fazer outra pergunta? (s/n): ")
    if resposta_continuar.strip().lower() in {'s', 'sim'}:
        continuar = True
    else:
        continuar = False
        print("Encerrando o programa. Até logo!")
        

