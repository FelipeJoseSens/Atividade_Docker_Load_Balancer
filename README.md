Aqui está um **README pronto, completo e bem estruturado** para você copiar e colar direto na sua entrega.

---

# 📄 README.md

```markdown
# 🧱 Sistema de Load Balancing com Docker e Python

## 📌 Descrição do Projeto

Este projeto implementa um sistema distribuído simples utilizando Docker, Python e Flask, composto por dois servidores backend (workers) e um load balancer responsável por distribuir as requisições entre eles.

O objetivo é simular um ambiente de arquitetura distribuída com balanceamento de carga utilizando o algoritmo **Round Robin**.

---

## ⚙️ Arquitetura do Sistema

O sistema é composto por três serviços:

- **Load Balancer** (exposto na porta 8080)
- **Worker 1** (servidor backend)
- **Worker 2** (servidor backend)

Fluxo de comunicação:

```

Cliente → Load Balancer → Worker 1 ou Worker 2

````

---

## 🔁 Algoritmo de Balanceamento

O algoritmo utilizado foi o **Round Robin**, que distribui as requisições de forma sequencial entre os servidores disponíveis.

Exemplo de distribuição:

```

Requisição 1 → Worker 1
Requisição 2 → Worker 2
Requisição 3 → Worker 1
Requisição 4 → Worker 2

````

---

## 🛠️ Tecnologias Utilizadas

* Python 3.10
* Flask
* Docker
* Docker Compose
* Requests (HTTP client)

---

## 📁 Estrutura do Projeto

```

.
├── app.py              # Código dos workers
├── lb.py               # Load balancer (proxy HTTP)
├── Dockerfile          # Build dos workers
├── Dockerfile.lb       # Build do load balancer
└── docker-compose.yml  # Orquestração dos containers

```

---

## ▶️ Como Executar o Projeto

### 1. Build e inicialização dos containers

```bash
docker-compose up --build
```

---

### 2. Acessar o sistema

Abra no navegador ou use curl:

```bash
http://localhost:8080
```

---

## 🧪 Como Testar o Balanceamento

Execute múltiplas requisições:

```bash
for ($i=0; $i -lt 10; $i++) { curl http://localhost:8080 }
```

Saída esperada:

```
Resposta do worker1 | Path: /
Resposta do worker2 | Path: /
Resposta do worker1 | Path: /
Resposta do worker2 | Path: /
```

---

## 📌 Funcionalidades Implementadas

* ✔ Load Balancer HTTP funcional
* ✔ Distribuição de carga com Round Robin
* ✔ Dois servidores backend independentes
* ✔ Comunicação via Docker Network
* ✔ Proxy reverso simples em Python
* ✔ Containerização completa com Docker Compose

---

## 📊 Resultado

O sistema demonstra um modelo básico de arquitetura distribuída com balanceamento de carga, simulando cenários reais utilizados em sistemas escaláveis na nuvem.

---

## 🚀 Possíveis Melhorias Futuras

* Implementação de algoritmo Least Connections
* Health check automático dos servidores
* Adição de logs estruturados
* Escalabilidade com múltiplos workers
* Substituição do load balancer por NGINX ou AWS ELB

---

## 👨‍💻 Autor

Projeto desenvolvido para fins acadêmicos, com foco em arquitetura de sistemas distribuídos e balanceamento de carga.

```

---
