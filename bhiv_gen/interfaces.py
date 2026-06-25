from abc import ABC, abstractmethod
from typing import Any, Dict, Iterable


class LatentGenerator(ABC):
    """Abstract interface for a latent-to-frame generator.

    Concrete implementations (neural models) should implement `generate_frames` and
    remain deterministic given the same seed and inputs.
    """

    @abstractmethod
    def generate_frames(self, scene: Dict[str, Any], seed: int, out_dir: str) -> Dict[str, Any]:
        pass


class SuperResolutionInterface(ABC):
    @abstractmethod
    def upsample(self, frames_dir: str, out_dir: str) -> None:
        pass


class RenderQueue:
    """Simple queue placeholder for future render orchestration.

    For this sprint it remains local and synchronous, but the abstraction
    allows future plug-and-play remote renderers.
    """

    def __init__(self):
        self.tasks = []

    def push(self, task: Dict[str, Any]):
        self.tasks.append(task)

    def run_all(self):
        results = []
        for t in self.tasks:
            fn = t.get('fn')
            args = t.get('args', [])
            kwargs = t.get('kwargs', {})
            results.append(fn(*args, **kwargs))
        return results
