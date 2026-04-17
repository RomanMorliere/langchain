import os
from langchain_classic.tools import Tool, StructuredTool
from langchain_classic.agents import AgentExecutor, create_openai_tools_agent
from langchain_openai import ChatOpenAI
from langchain_classic import hub
from langchain_classic.memory import ConversationBufferMemory
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_experimental.tools import PythonREPLTool

from tools.database import rechercher_client, rechercher_produit
from tools.finance import obtenir_cours_action, obtenir_cours_crypto
from tools.calculs import calculer_tva, calculer_interets_composes, calculer_marge, calculer_mensualite_pret
from tools.api_publique import convertir_devise
from tools.texte import resumer_texte, formater_rapport, extraire_mots_cles
from tools.recommandation import recommander_produits
from tools.portefeuille import calculer_portefeuille

def creer_agent():
    """Cree l'agent avec memoire."""
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0, openai_api_key=os.getenv('OPENAI_API_KEY'))
    tavily_tool = TavilySearchResults(max_results=3)
    python_repl = PythonREPLTool()
    python_repl.description = "Execute du code Python pour calculs complexes."

    tools = [
        Tool(name='rechercher_client', func=rechercher_client,
             description="Recherche un client par nom ou ID (ex: C001). Retourne solde, type de compte, historique achats."),
        Tool(name='rechercher_produit', func=rechercher_produit,
             description="Recherche un produit par nom ou ID. Retourne prix HT, TVA, prix TTC, stock."),
        Tool(name='cours_action', func=obtenir_cours_action,
             description="Cours boursier d'une action. Entrée : symbole majuscule ex AAPL, MSFT."),
        Tool(name='cours_crypto', func=obtenir_cours_crypto,
             description="Cours d'une crypto. Entrée : symbole ex BTC, ETH."),
        
        StructuredTool.from_function(name='calculer_tva', func=calculer_tva,
             description="Calcule TVA et prix TTC."),
        StructuredTool.from_function(name='calculer_interets', func=calculer_interets_composes,
             description="Intérêts composés."),
        StructuredTool.from_function(name='calculer_marge', func=calculer_marge,
             description="Marge commerciale."),
        StructuredTool.from_function(name='calculer_mensualite', func=calculer_mensualite_pret,
             description="Mensualité prêt."),
        StructuredTool.from_function(name='convertir_devise', func=convertir_devise,
             description="Conversion de devises en temps réel."),

        Tool(name='resumer_texte', func=resumer_texte,
             description="Résume un texte et donne des statistiques."),
        Tool(name='formater_rapport', func=formater_rapport,
             description="Formate en rapport. Entrée : Cle1:Val1|Cle2:Val2."),
        Tool(name='extraire_mots_cles', func=extraire_mots_cles,
             description="Extrait les mots-clés d'un texte."),
        
        StructuredTool.from_function(name='recommander_produits', func=recommander_produits,
             description="Recommandations produits selon budget, catégorie et type de compte."),
        
        Tool(name='calculer_portefeuille', func=calculer_portefeuille,
             description="Calcule la valeur d'un portefeuille boursier. Entrée: SYMBOLE:QUANTITE|SYMBOLE:QUANTITE."),
        tavily_tool,
        Tool(name='python_repl', func=python_repl.run, description=python_repl.description)
    ]

    prompt = hub.pull("hwchase17/openai-tools-agent")
    agent = create_openai_tools_agent(llm=llm, tools=tools, prompt=prompt)
    memory = ConversationBufferMemory(memory_key="chat_history", return_messages=True)

    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        memory=memory,
        max_iterations=10,
        handle_parsing_errors=True
    )

    return agent_executor

def interroger_agent(agent, question: str):
    """Envoie une question a l'agent."""
    print(f"\n{'='*60}")
    print(f"Question : {question}")
    print('='*60)
    result = agent.invoke({"input": question})
    print(f"\nRéponse finale : {result['output']}")
    return result
