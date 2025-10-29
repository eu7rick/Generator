# src/models/choice.py

class Choice:
    """
    Representa uma escolha que o jogador pode fazer em um cenário.
    """
    def __init__(self, option: str, next_scenario_id: str):
        self.option = option
        self.next_scenario_id = next_scenario_id # ID do próximo cenário ou identificador de final

    def execute(self) -> str:
        """
        Executa a escolha, retornando a opção selecionada.
        Pode ser expandido para incluir lógica mais complexa.
        """
        return self.option

    def __str__(self):
        return self.option

