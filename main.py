# main.py

import os
from dotenv import load_dotenv
from src.models.character import Hero, Villain
from src.models.choice import Choice
from src.models.scenario import Scenario
from src.models.story import Story
from src.database.database_setup import create_database

def main():
    """
    Função principal do gerador de histórias interativas.
    """
    # Carrega variáveis de ambiente
    load_dotenv()
    
    # Cria o banco de dados se não existir
    create_database()
    
    print("=" * 50)
    print("🎭 GERADOR DE HISTÓRIAS INTERATIVAS COM GEMINI 🎭")
    print("=" * 50)
    print()
    
    # Configuração do personagem principal
    player_name = input("Qual é o nome do seu herói? ").strip()
    if not player_name:
        player_name = "Aventureiro"
    
    print(f"\nOlá, {player_name}! Escolha sua habilidade especial:")
    print("1. Espada Flamejante")
    print("2. Magia Arcana")
    print("3. Furtividade Sombria")
    print("4. Força Titânica")
    
    ability_choice = input("Sua escolha (1-4): ").strip()
    abilities = {
        "1": "Espada Flamejante",
        "2": "Magia Arcana", 
        "3": "Furtividade Sombria",
        "4": "Força Titânica"
    }
    
    ability = abilities.get(ability_choice, "Coragem Inabalável")
    hero = Hero(player_name, ability)
    
    # Criação dos cenários da história
    scenarios = create_sample_scenarios()
    
    # Inicia a história
    story = Story("inicio_jornada", scenarios, hero)
    
    try:
        story.start()
    except KeyboardInterrupt:
        print("\n\nObrigado por jogar! Até a próxima aventura! 🌟")
    except Exception as e:
        print(f"\nOcorreu um erro inesperado: {e}")
        print("Por favor, reinicie o jogo.")

def create_sample_scenarios():
    """
    Cria cenários de exemplo para demonstrar o funcionamento do sistema.
    """
    # Cenário inicial
    choice_a1 = Choice("Seguir para a cidade misteriosa", "cidade_misteriosa")
    choice_a2 = Choice("Explorar a floresta encantada", "floresta_encantada")
    choice_a3 = Choice("Investigar as ruínas antigas", "ruinas_antigas")
    
    scenario_inicio = Scenario(
        id="inicio_jornada",
        description="""Você desperta em uma clareira desconhecida. O sol está se pondo, pintando o céu de laranja e roxo.
        
À sua frente, três caminhos se abrem:
- Um caminho de pedras que leva a uma cidade envolta em névoa
- Uma trilha serpenteante que adentra uma floresta de árvores gigantescas
- Um caminho rochoso que sobe em direção a ruínas no topo de uma colina

O vento sussurra segredos antigos. Sua aventura está apenas começando...""",
        choices=[choice_a1, choice_a2, choice_a3]
    )
    
    # Cenário da cidade misteriosa
    choice_b1 = Choice("Entrar na taverna \'O Dragão Adormecido\'", "taverna_dragao")
    choice_b2 = Choice("Procurar o sábio da torre", "torre_sabio")
    choice_b3 = Choice("Investigar os sussurros no beco escuro", "beco_misterioso")
    
    scenario_cidade = Scenario(
        id="cidade_misteriosa",
        description="""A cidade está envolta em uma névoa estranha que parece pulsar com vida própria.
        
As ruas de paralelepípedos ecoam seus passos enquanto você observa:
- Uma taverna acolhedora com luz dourada vazando pelas janelas
- Uma torre alta onde uma luz azul brilha no topo
- Um beco escuro de onde vêm sussurros incompreensíveis

Os poucos habitantes que você vê caminham como se estivessem em transe...""",
        choices=[choice_b1, choice_b2, choice_b3]
    )
    
    # Cenário da floresta encantada
    choice_c1 = Choice("Seguir o rio cristalino", "rio_cristalino")
    choice_c2 = Choice("Investigar a luz dançante entre as árvores", "luz_dancante")
    choice_c3 = Choice("Procurar abrigo na cabana abandonada", "cabana_abandonada")
    
    scenario_floresta = Scenario(
        id="floresta_encantada",
        description="""A floresta é um mundo à parte. Árvores colossais se erguem como catedrais naturais,
        suas copas se perdendo na penumbra verdejante.
        
Você percebe três possibilidades:
- Um rio de águas cristalinas que reflete estrelas mesmo durante o dia
- Luzes multicoloridas que dançam entre os troncos como fadas
- Uma pequena cabana de madeira que parece abandonada há décadas

O ar está carregado de magia antiga e possibilidades infinitas...""",
        choices=[choice_c1, choice_c2, choice_c3]
    )
    
    # Cenário das ruínas antigas
    choice_d1 = Choice("Decifrar as inscrições na entrada", "inscricoes_entrada")
    choice_d2 = Choice("Explorar o altar no centro", "altar_central")
    choice_d3 = Choice("Investigar a passagem subterrânea", "passagem_subterranea")
    
    scenario_ruinas = Scenario(
        id="ruinas_antigas",
        description="""As ruínas se erguem majestosas contra o céu estrelado. Pedras milenares contam histórias
        de uma civilização perdida no tempo.
        
Três elementos chamam sua atenção:
- Inscrições em uma língua desconhecida gravadas na entrada principal
- Um altar de pedra negra no centro do complexo, ainda emanando energia
- Uma escadaria que desce para as profundezas da terra

O vento carrega ecos de vozes antigas, como se os espíritos do passado ainda habitassem este lugar...""",
        choices=[choice_d1, choice_d2, choice_d3]
    )
    
    # Cenários finais (exemplos)
    scenario_final_bom = Scenario(
        id="final_heroi",
        description="""🌟 FINAL HEROICO 🌟

Sua jornada chegou ao fim de forma gloriosa! Através de suas escolhas corajosas e sábias,
você conseguiu desvendar os mistérios deste mundo e se tornar uma lenda.

As pessoas cantarão suas façanhas por gerações, e sua história será lembrada como
um exemplo de heroísmo e determinação.

Parabéns, herói! Sua aventura foi verdadeiramente épica! ⚔️✨""",
        choices=[]
    )
    
    return {
        "inicio_jornada": scenario_inicio,
        "cidade_misteriosa": scenario_cidade,
        "floresta_encantada": scenario_floresta,
        "ruinas_antigas": scenario_ruinas,
        "final_heroi": scenario_final_bom,
        # Adicione mais cenários conforme necessário
        "taverna_dragao": scenario_final_bom,  # Placeholder
        "torre_sabio": scenario_final_bom,     # Placeholder
        "beco_misterioso": scenario_final_bom, # Placeholder
        "rio_cristalino": scenario_final_bom,  # Placeholder
        "luz_dancante": scenario_final_bom,    # Placeholder
        "cabana_abandonada": scenario_final_bom, # Placeholder
        "inscricoes_entrada": scenario_final_bom, # Placeholder
        "altar_central": scenario_final_bom,   # Placeholder
        "passagem_subterranea": scenario_final_bom # Placeholder
    }

if __name__ == "__main__":
    main()

