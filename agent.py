import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_tool_calling_agent, AgentExecutor
from langchain_core.prompts import ChatPromptTemplate
from tjrj_scraper import search_tjrj_jurisprudence

# Load environment variables
load_dotenv()

# Setup the LLM
# Make sure to have GOOGLE_API_KEY in your .env file
llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)

# Setup the tools
tools = [search_tjrj_jurisprudence]

# Create a prompt exactly for our lawyer assistant
prompt = ChatPromptTemplate.from_messages([
    ("system", "Você é um assistente jurídico especializado em pesquisar jurisprudências no TJRJ. "
               "Sua tarefa é usar as ferramentas ao seu dispor para buscar casos reais baseados no que o usuário pedir. "
               "Preste atenção e nunca invente casos (alucinação). Use sempre a ferramenta de busca do TJRJ."),
    ("human", "{input}"),
    ("placeholder", "{agent_scratchpad}"),
])

# Create the agent
agent = create_tool_calling_agent(llm, tools, prompt)

# Create an agent executor by passing in the agent and tools
agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True)

if __name__ == "__main__":
    print("🚀 Iniciando o Assistente Jurídico (TJRJ Scraper Agent)...")
    
    query = "encontre jurisprudência sobre plantio de cannabis"
    print(f"\\nUsuário: {query}")
    response = agent_executor.invoke({"input": query})
    print(f"\\nAssistente:\\n{response['output']}")
    
    query2 = "agora encontre sobre importação de sementes"
    print(f"\\nUsuário: {query2}")
    response2 = agent_executor.invoke({"input": query2})
    print(f"\\nAssistente:\\n{response2['output']}")

