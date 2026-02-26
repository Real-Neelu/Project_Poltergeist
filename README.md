# 👻 Project Poltergeist  
Autonomous API Deception & Immune System  

## Overview

Project Poltergeist is an intelligent reverse proxy that:

- Intercepts API traffic
- Detects behavioral anomalies using a Graph Neural Network
- Redirects attackers to a high-fidelity Ghost API
- Auto-generates defensive patches using an SLM
- Tracks honeytoken interactions

Instead of blocking attackers, we waste their time and harvest intelligence.

---

## Architecture

Reverse Proxy → GNN Engine → Decision Layer  
→ Legit traffic → Real Backend  
→ Malicious traffic → Ghost API → Honeytoken Tracker → Patch Generator  

---

## AMD Optimization Strategy

### ROCm
Deploy GNN inference using ROCm-enabled PyTorch builds on AMD GPUs.

### ZenDNN
Accelerate CPU inference on EPYC using ZenDNN backend for PyTorch.

### AOMP
Compile Go proxy and Python dependencies with AMD Optimizing C/C++ Compiler for low-latency performance.

---

## Installation

```bash
git clone https://github.com/yourusername/project-poltergeist
cd project-poltergeist
docker-compose up --build
