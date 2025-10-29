# src/models/story.py

from typing import Dict, Optional
from .scenario import Scenario
from .history import History
from .character import Character, Hero
from .choice import Choice

class Story:
    """
    Gerencia o fluxo principal da história, incluindo cenários, histórico e personagens.
    """
    def __init__(self, initial_scenario_id: str, scenarios: Dict[str, Scenario], player_character: Character):
        self.scenarios = scenarios
        self.current_scenario_id = initial_scenario_id
        self.history = History()
        self.player_character = player_character
        self.is_finished = False

    def start(self):
        """
        Inicia a história.
        """
        print(f"\nBem-vindo(a) à aventura, {self.player_character.name}!")
        print(self.player_character.interagir())
        self._play_current_scenario()

    def _play_current_scenario(self):
        """
        Apresenta o cenário atual e aguarda a escolha do jogador.
        """
        while not self.is_finished:
            current_scenario = self.scenarios.get(self.current_scenario_id)
            if not current_scenario:
                print("Fim da história: Cenário inválido ou final da jornada!")
                self.is_finished = True
                break

            print(current_scenario.show())

            self._get_player_choice(current_scenario)

    def _get_player_choice(self, current_scenario: Scenario):
        """
        Obtém a escolha do jogador e atualiza o estado da história.
        """
        while True:
            try:
                choice_input = input("Sua escolha (número): ").strip()
                if choice_input.lower() == \'sair\':
                    self.is_finished = True
                    print("Saindo da história. Até a próxima!")
                    break
                if choice_input.lower() == \'hist\':
                    print(self.history.display_summary())
                    continue # Volta para pedir a escolha novamente

                choice_index = int(choice_input) - 1
                selected_choice = current_scenario.get_choice(choice_index)

                if selected_choice:
                    self.history.register(current_scenario.id, selected_choice.option)
                    self.current_scenario_id = selected_choice.next_scenario_id

                    # Lógica para verificar se é um final (pode ser aprimorada)
                    if self.current_scenario_id not in self.scenarios:
                        print(f"\nVOCÊ ALCANÇOU O FIM! {selected_choice.option}")
                        self.is_finished = True
                        print(self.history.display_summary())
                    break
                else:
                    print("Escolha inválida. Por favor, digite um número válido.")
            except ValueError:
                print("Entrada inválida. Por favor, digite um número.")

    def restart(self, initial_scenario_id: str):
        """
        Reinicia a história para um novo começo.
        """
        self.history.clear()
        self.current_scenario_id = initial_scenario_id
        self.is_finished = False
        print("\n--- História Reiniciada! ---\n")
        self.start()

# Exemplo de uso (para testar a classe Story)
if __name__ == "__main__":
    # Personagem
    player_name = input("Qual o nome do seu Herói? ")
    hero = Hero(player_name, "coragem inabalável")

    # Cenários (simulados para teste)
    choice_a1 = Choice("Ir para a cidade", "cidade_velha")
    choice_a2 = Choice("Explorar a floresta", "floresta_mistica")
    scenario_a = Scenario("inicio_jornada", "Você está em uma encruzilhada. Para onde você vai?", [choice_a1, choice_a2])

    choice_b1 = Choice("Falar com o prefeito", "fim_bom") # Exemplo de final
    choice_b2 = Choice("Ir para a taverna", "taverna_racha")
    scenario_b = Scenario("cidade_velha", "Você chegou à cidade velha. O que você faz?", [choice_b1, choice_b2])

    choice_c1 = Choice("Seguir o caminho da luz", "fim_medio")
    choice_c2 = Choice("Adentrar a escuridão", "fim_ruim")
    scenario_c = Scenario("floresta_mistica", "A floresta é densa e cheia de mistérios. O que você faz?", [choice_c1, choice_c2])

    scenarios = {
        "inicio_jornada": scenario_a,
        "cidade_velha": scenario_b,
        "floresta_mistica": scenario_c
    }

    story = Story("inicio_jornada", scenarios, hero)
    story.start()

