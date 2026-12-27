from huggingface_hub import hf_hub_download

for name in ("config.json", "model.safetensors", "vocab.txt"):
    hf_hub_download(
        "google/bert_uncased_L-2_H-128_A-2",
        filename=name,
        revision="30b0a37ccaaa32f332884b96992754e246e48c5f",
        local_dir="build/model",
    )
