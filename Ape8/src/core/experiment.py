"""Patrón Template Method: define el esqueleto común de cada experimento."""
from abc import ABC, abstractmethod
from src.config import Config


class Experiment(ABC):
    titulo: str = "Experimento"

    def __init__(self, config: Config):
        self.config = config

    def run(self) -> dict:
        """Esqueleto fijo: preparar -> ejecutar -> reportar."""
        self.config.graficas_dir.mkdir(parents=True, exist_ok=True)
        self.config.tablas_dir.mkdir(parents=True, exist_ok=True)
        print(f"\n{'=' * 70}\n{self.titulo}\n{'=' * 70}")
        resultado = self.execute()
        print("-> Experimento finalizado.")
        return resultado

    @abstractmethod
    def execute(self) -> dict:
        """Paso variable que implementa cada experimento concreto."""
