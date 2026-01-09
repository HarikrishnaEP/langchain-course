from urllib import response
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_ollama import ChatOllama

import os
load_dotenv()

def main():
    print("Hello from langchain-course!")

    print(os.getenv("GROQ_API_KEY"))

    information = """Ernesto "Che" Guevara[b] (14 May 1928[a] – 9 October 1967) was an Argentine Marxist revolutionary, physician, author, guerrilla leader, diplomat, politician and military theorist. A major figure of the Cuban Revolution, his stylized visage has become a countercultural symbol of rebellion and global insignia in popular culture.[6]
                    As a young medical student, Guevara travelled throughout South America and was appalled by the poverty, hunger, and disease he witnessed.[7][8] His burgeoning desire to help overturn what he saw as the capitalist exploitation of Latin America by the United States prompted his involvement in Guatemala's social reforms under President Jacobo Árbenz, whose eventual CIA-assisted overthrow at the behest of the United Fruit Company solidified Guevara's political ideology.[7] Later in Mexico City, Guevara met Raúl and Fidel Castro, joined their 26th of July Movement, and sailed to Cuba aboard the yacht Granma with the intention of overthrowing US-backed dictator Fulgencio Batista.[9] Guevara soon rose to prominence among the insurgents, was promoted to second-in-command, and played a pivotal role in the two-year guerrilla campaign which deposed the Batista regime.[10]
                    After the Cuban Revolution, Guevara played key roles in the new government. These included reviewing the appeals and death sentences for those convicted as war criminals during the revolutionary tribunals,[11] instituting agrarian land reform as minister of industries, helping spearhead a successful nationwide literacy campaign, serving as both president of the National Bank and instructional director for Cuba's armed forces, and traversing the globe as a diplomat on behalf of Cuban socialism. Such positions also allowed him to play a central role in training the militia forces who repelled the Bay of Pigs Invasion,[12] and bringing Soviet nuclear-armed ballistic missiles to Cuba, a decision which ultimately precipitated the 1962 Cuban Missile Crisis.[13] Additionally, Guevara was a prolific writer and diarist, composing a seminal guerrilla warfare manual, along with a best-selling memoir about his youthful continental motorcycle journey. His experiences and studying of Marxism–Leninism led him to posit that the Third World's underdevelopment and dependence was an intrinsic result of imperialism, neocolonialism, and monopoly capitalism, with the only remedies being proletarian internationalism and world revolution.[14][15] Guevara left Cuba in 1965 to foment continental revolutions across both Africa and South America,[16] first unsuccessfully in Congo-Kinshasa and later in Bolivia, where he was captured by CIA-assisted Bolivian forces and summarily executed.[17]
                    Guevara remains both a revered and reviled historical figure, polarized in the collective imagination in a multitude of biographies, memoirs, essays, documentaries, songs, and films. As a result of his perceived martyrdom, poetic invocations for class struggle, and desire to create the consciousness of a "new man" driven by moral rather than material incentives,[18] Guevara has evolved into a quintessential icon of various leftist movements. In contrast, his critics on the political right accuse him of promoting authoritarianism and endorsing violence against his political opponents. Despite disagreements on his legacy, Time named him one of the 100 most influential people of the 20th century,[19] while an Alberto Korda photograph of him, titled Guerrillero Heroico, was cited by the Maryland Institute College of Art as "the most famous photograph in the world".[20]
                    """
    summary_template = """
                        You are a helpful assistant.

                        Using ONLY the information provided below, do the following:
                        1. Write a short summary
                        2. List exactly two interesting facts

                        Information:
                        {information}

                        Return the output in MARKDOWN format.
                        """


    summary_prompt_template = PromptTemplate(
        input_variables=["information"],
        template=summary_template
    )

    # llm = ChatGroq(temperature=0,model="llama-3.1-8b-instant")
    llm = ChatOllama(temperature=0,model="gemma3:270m")
    chain = summary_prompt_template | llm

    response = chain.invoke({"information": information})
    print(response.content)

    # response = llm.invoke("Say hello in one sentence")
    # print(response.content)   # ✅ THIS IS REQUIRED

if __name__ == "__main__":
    main()
