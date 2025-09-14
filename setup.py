from dotenv import load_dotenv
from huggingface_hub import snapshot_download

from os import getenv

model = getenv("MODEL")

if not model:
    load_dotenv()
    model = getenv("MODEL")
    if not model:
        raise Exception("Model variable not setted!")

snapshot_download(model, local_dir=f"models/{model.replace('/','-')}")
