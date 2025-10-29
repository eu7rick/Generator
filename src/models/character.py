# src/models/character.py

from abc import ABC, abstractmethod

class Character(ABC):
    """
    Classe abstrata base para personagens.
    Define a interface comum para todos os tipos de personagens.
    """
    def __init__(self, name: str, char_type: str):
        self.name = name
        self.char_type = char_type

    @abstractmethod
    def interagir(self) -> str:
        """
        Método abstrato para definir como o personagem interage.
        Será implementado pelas subclasses.
        """
        pass

class Hero(Character):
    """
    Subclasse para representar um personagem Herói.
    """
    def __init__(self, name: str, ability: str):
        super().__init__(name, "Herói")
        self.ability = ability

    def interagir(self) -> str:
        """
        Implementação da interação para um Herói.
        """
        return f"{self.name}, o {self.char_type} com a habilidade de {self.ability}, está pronto para a ação!"

class Villain(Character):
    """
    Subclasse para representar um personagem Vilão.
    """
    def __init__(self, name: str, power: str):
        super().__init__(name, "Vilão")
        self.power = power

    def interagir(self) -> str:
        """
        Implementação da interação para um Vilão.
        """
        return f"{self.name}, o {self.char_type} com o poder de {self.power}, surge para desafiar você!"

# Exemplo de uso (para testar as classes de personagem)
if __name__ == "__main__":
    hero = Hero("Arthur", "Espada Flamejante")
    villain = Villain("Morgoth", "Magia Negra")

    print(hero.interagir())
    print(villain.interagir())

    # Demonstração de polimorfismo (embora simples aqui)
    characters = [hero, villain]
    for char in characters:
        print(f"Tipo: {char.char_type} - {char.interagir()}")

