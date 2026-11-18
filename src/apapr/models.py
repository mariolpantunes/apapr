"""Models used by the demos: the FLM model ids and the store of trained Keras models.

Only *trained models* are stored (assets/models/<name>.weights.h5). Everything else a demo shows is recomputed on every run:
`load_or_fit` trains and saves the model when its file is missing, and loads it otherwise.
"""

from pathlib import Path

# API ids of the installed FastFlowLM models (display names: gemma-4-E2B-it, embeddinggemma-300m, whisper-large-v3-turbo)
FLM = {"chat": "gemma4-it:e2b", "embed": "embed-gemma:300m", "audio": "whisper-v3:turbo"}

MODELS_DIR = Path(__file__).resolve().parents[2] / "assets" / "models"


def load_or_fit(model, name: str, fit) -> bool:
    """Load the stored weights of `model` from assets/models/<name>.weights.h5; if the file is missing, call `fit(model)` and store them.
    Returns True when the model was trained now."""
    path = MODELS_DIR / f"{name}.weights.h5"
    if path.exists():
        model.load_weights(path)
        print(f"loaded stored model {path.name}")
        return False
    print(f"no stored model {path.name}: training")
    fit(model)
    path.parent.mkdir(parents=True, exist_ok=True)
    model.save_weights(path)
    return True
