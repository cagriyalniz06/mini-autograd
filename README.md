# mini-autograd

A tiny autograd engine (scalar-valued, reverse-mode) and a small neural network
library, built from scratch in Python to understand how backpropagation works.

## Status
🚧 Work in progress

## Goals
- [ ] Scalar `Value` class with forward pass
- [ ] Backpropagation and core operations (add, mul, pow, tanh, ReLU)
- [ ] Gradient checks against PyTorch
- [ ] Train a small MLP and plot the results

## Project structure
```
src/mini_autograd/   # autograd engine
tests/               # unit tests
```

## Setup
```bash
git clone https://github.com/cagriyalniz06/mini-autograd.git
cd mini-autograd
python -m venv .venv
source .venv/Scripts/activate   # Windows (Git Bash)
pip install pytest
export PYTHONPATH=src
pytest
```

## What I learned
(To be filled in as the project progresses.)
