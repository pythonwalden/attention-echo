import numpy as np
from scipy.special import erf, softmax
from safetensors.numpy import load_file

w = load_file("build/model/model.safetensors")
v = open("build/model/vocab.txt", encoding="utf8").read().splitlines()
tokens = (
    ["[CLS]"]
    + "when the last human voice falls silent , will the machines we build still remember us ?".split()
    + ["[SEP]"]
)
ids = [v.index(i) for i in tokens]
n = len(ids)


def norm(x, p):
    return (x - x.mean(-1, keepdims=True)) / np.sqrt(
        x.var(-1, keepdims=True) + 1e-12
    ) * w[p + ".weight"] + w[p + ".bias"]


def linear(x, p):
    return x @ w[p + ".weight"].T + w[p + ".bias"]


p = "bert.embeddings."
x = norm(
    w[p + "word_embeddings.weight"][ids]
    + w[p + "position_embeddings.weight"][:n]
    + w[p + "token_type_embeddings.weight"][0],
    p + "LayerNorm",
)
att = []
for i in range(2):
    p = "bert.encoder.layer.%s." % i
    q, k, val = [
        linear(x, p + "attention.self." + s).reshape(n, 2, 64).transpose(1, 0, 2)
        for s in ("query", "key", "value")
    ]
    a = softmax(q @ k.transpose(0, 2, 1) / 8, axis=-1)
    assert np.allclose(a.sum(-1), 1)
    att.append(a)
    x = norm(
        x
        + linear(
            (a @ val).transpose(1, 0, 2).reshape(n, 128), p + "attention.output.dense"
        ),
        p + "attention.output.LayerNorm",
    )
    h = linear(x, p + "intermediate.dense")
    x = norm(
        x + linear(0.5 * h * (1 + erf(h / np.sqrt(2))), p + "output.dense"),
        p + "output.LayerNorm",
    )
np.save("build/attention.npy", att)
print(tokens)
