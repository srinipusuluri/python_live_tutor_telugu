"""Python Zero-to-Practice (తెలుగు) | 10 · Python లైబ్రరీలు | పాఠం 52: PyTorch ఫ్రేమ్‌వర్క్

PyTorch ఒక machine-learning framework. దీనిలో tensor operations, automatic differentiation (gradients ను తనంతట తానే లెక్కించడం) ఉంటాయి. ఈ ఉదాహరణ ఎక్కువగా వాడే పది APIs చూపిస్తుంది, ఇది Google Colab లో run అవుతుంది.

Run చేయడానికి:  python 10_06_pytorch.py

ఆశించిన output (Expected output):
    tensor([[0., 0.],
            [0., 0.]])
    tensor([[0, 1, 2],
            [3, 4, 5]])
    tensor([[ 7., 10.],
            [15., 22.]])
    tensor(2.5000)
    torch.Size([4, 2])
    Training step finished
"""

import torch
import torch.nn as nn

x = torch.tensor([[1.0, 2.0], [3.0, 4.0]])     # 1. tensor(): ఒక tensor తయారుచేస్తుంది
print(torch.zeros(2, 2))                       # 2. zeros(): అన్నీ సున్నాలతో tensor
print(torch.arange(0, 6).reshape(2, 3))        # 3. arange(), 4. reshape()
print(x @ x)                                   # 5. matmul (@): matrix గుణకారం
print(x.mean())                                # 6. mean(): సగటు (average)
print(torch.cat([x, x]).shape)                 # 7. cat(): tensors ను కలుపుతుంది
model = nn.Linear(2, 1)                        # 8. nn.Linear(): ఒక layer
optimizer = torch.optim.SGD(model.parameters(), lr=0.01)  # 9. SGD(): ఒక optimizer
loss = model(x).pow(2).mean()
loss.backward()                                # 10. backward(): gradients లెక్కిస్తుంది
optimizer.step()
print("Training step finished")
