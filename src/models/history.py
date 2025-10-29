# src/models/history.py

from typing import List, Tuple

class History:
    """
    Gerencia o histórico de escolhas feitas pelo jogador durante a história.
    """
    def __init__(self):
        self.choices_made: List[Tuple[str, str]] = [] # Armazena (ID do cenário, opção escolhida)

    def register(self, scenario_id: str, choice_option: str):
        """
        Registra uma escolha feita pelo jogador.
        """
        self.choices_made.append((scenario_id, choice_option))
        print(f"DEBUG: Escolha registrada: Cenário \'{scenario_id}\", Opção \'{choice_option}\"")

    def display_summary(self) -> str:
        """
        Exibe um resumo das escolhas feitas até o momento.
        """
        if not self.choices_made:
            return "Nenhuma escolha foi feita ainda."

        summary = "\n--- Seu Histórico de Escolhas ---\n"
        for i, (scenario_id, choice_option) in enumerate(self.choices_made):
            summary += f"{i + 1}. No cenário \'{scenario_id}\", você escolheu: \'{choice_option}\'\n"
        return summary

    def clear(self):
        """
        Limpa o histórico de escolhas.
        """
        self.choices_made = []

# Exemplo de uso (para testar a classe History)
if __name__ == "__main__":
    history = History()
    history.register("floresta_inicio", "Entrar na caverna escura")
    history.register("caverna_entrada", "Acender uma tocha")
    history.register("cruzamento_ruins", "Investigar o barulho")

    print(history.display_summary())

    history.clear()
    print("\nHistórico após limpar:")
    print(history.display_summary())

