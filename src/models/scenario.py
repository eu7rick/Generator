# src/models/scenario.py

from typing import List, Dict
from .choice import Choice

class Scenario:
    """
    Representa um cenário na história, com sua descrição e escolhas possíveis.
    """
    def __init__(self, id: str, description: str, choices: List[Choice]):
        self.id = id
        self.description = description
        self.choices = choices

    def show(self) -> str:
        """
        Retorna a descrição do cenário e as opções de escolha formatadas.
        """
        output = f"\n--- Cenário: {self.id} ---\n"
        output += f"{self.description}\n\n"
        output += "Escolha sua próxima ação:\n"
        for i, choice in enumerate(self.choices):
            output += f"{i + 1}. {choice.option}\n"
        return output

    def get_choice(self, index: int) -> Choice | None:
        """
        Retorna uma escolha com base no índice fornecido pelo usuário.
        """
        if 0 <= index < len(self.choices):
            return self.choices[index]
        return None

# Exemplo de uso (para testar a classe Scenario)
if __name__ == "__main__":
    # Criando algumas escolhas
    choice1 = Choice("Entrar na caverna escura", "caverna_entrada")
    choice2 = Choice("Seguir a trilha iluminada", "trilha_floresta")
    choice3 = Choice("Voltar para a vila", "vila_segura")

    # Criando um cenário
    initial_scenario = Scenario(
        id="floresta_inicio",
        description="Você se encontra em uma floresta densa. À sua frente, há uma caverna escura. À direita, uma trilha iluminada.",
        choices=[choice1, choice2]
    )

    print(initial_scenario.show())

    # Testando a obtenção de uma escolha
    selected_choice = initial_scenario.get_choice(0)
    if selected_choice:
        print(f"Você escolheu: \'{selected_choice.option}\'. Próximo destino: {selected_choice.next_scenario_id}")

