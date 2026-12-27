from inference import *
import torch
from transformers import BertModel

model = BertModel.from_pretrained(
    "build/model", local_files_only=True, attn_implementation="eager"
).eval()
with torch.no_grad():
    ref = model(torch.tensor([ids]), output_attentions=True).attentions
err = np.max(np.abs(np.array(att) - torch.stack(ref).numpy()[:, 0]))
print("Max attention error", err)
assert err < 1e-4
