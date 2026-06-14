# Atividade NS-3 em Python

## Objetivo

Esta atividade tem como objetivo instalar o simulador de redes NS-3, configurar os bindings Python, executar os exemplos do tutorial e desenvolver duas simulações:

* Exercício 1: Modificação do exemplo `first.py`.
* Exercício 2: Expansão da topologia para três nós (P1 → P2 → P3).

---

# 1. Atualização do Sistema

Antes da instalação do NS-3, foi realizada a atualização dos pacotes do sistema operacional.

```bash
sudo apt update
sudo apt upgrade -y
```

---

# 2. Instalação das Dependências

Foram instaladas as dependências necessárias para compilação e execução do NS-3.

```bash
sudo apt install -y \
git \
cmake \
g++ \
gcc \
python3 \
python3-pip \
python3-dev \
python3-venv \
ninja-build \
libxml2 \
libxml2-dev
```

### Função de cada pacote

| Pacote      | Função                               |
| ----------- | ------------------------------------ |
| git         | Controle de versão                   |
| cmake       | Configuração da compilação           |
| gcc/g++     | Compiladores C/C++                   |
| python3     | Interpretador Python                 |
| pip         | Gerenciador de pacotes Python        |
| ninja-build | Sistema de build utilizado pelo NS-3 |
| libxml2     | Biblioteca utilizada pelo simulador  |

---

# 3. Download do NS-3

O código-fonte do NS-3 foi obtido através do Git.

```bash
git clone --branch ns-3.47 https://gitlab.com/nsnam/ns-3-dev.git ns-3.47
```

Acessando o diretório:

```bash
cd ns-3.47
```

---

# 4. Configuração do Ambiente Python

Durante a instalação foi encontrado o erro:

```text
externally-managed-environment
```

Esse erro ocorre porque versões recentes do Ubuntu e Kali Linux impedem a instalação direta de pacotes Python no sistema.

Foi utilizado um ambiente virtual Python:

```bash
python3 -m venv ns3-env
source ns3-env/bin/activate
```

Posteriormente:

```bash
pip install cppyy
```

---

# 5. Configuração do NS-3

Após instalar as dependências, o simulador foi configurado com suporte a exemplos e testes.

```bash
./ns3 configure --enable-examples --enable-tests -- -DNS3_PYTHON_BINDINGS=ON
```

---

# 6. Compilação

O projeto foi compilado utilizando:

```bash
./ns3 build
```

Essa etapa gera os arquivos necessários para execução das simulações.

---

# 7. Execução do Exemplo Original

Foi executado o exemplo padrão do tutorial.

```bash
./ns3 run examples/tutorial/first.py
```

Topologia original:

```text
P1 -------- P2
```

Características:

* 2 nós
* Link Point-to-Point
* Rede 10.1.1.0/24
* Porta UDP 9

---

# 8. Exercício 1

O primeiro exercício consistiu em modificar o exemplo original.

## Alterações realizadas

### Velocidade do enlace

De:

```python
5Mbps
```

Para:

```python
100Mbps
```

### Endereço IP

De:

```python
10.1.1.0/24
```

Para:

```python
192.168.10.0/24
```

### Porta UDP

De:

```python
9
```

Para:

```python
8080
```

Topologia utilizada:

```text
P1 -------- P2
```

Execução:

```bash
./ns3 run scratch/exercicio1.py
```

---

# 9. Exercício 2

O segundo exercício consistiu em expandir a rede para três nós.

Topologia criada:

```text
P1 -------- P2 -------- P3
```

Características:

* 3 nós
* 2 enlaces ponto-a-ponto
* 2 redes IP
* Roteamento automático

### Rede 1

```text
10.1.1.0/24
```

### Rede 2

```text
10.1.2.0/24
```

### Comunicação

O servidor UDP Echo foi instalado no nó P2.

O cliente UDP Echo foi instalado no nó P3.

Fluxo da comunicação:

```text
P3 → P2
```

Execução:

```bash
./ns3 run scratch/exercicio2.py
```

---

# 10. Controle de Versão com Git

Foi criado um repositório Git para armazenar os arquivos da atividade.

Inicialização:

```bash
git init
```

Adição dos arquivos:

```bash
git add .
```

Criação do commit:

```bash
git commit -m "Atividade NS3"
```

---

# 11. Publicação no GitHub

Foi criado um repositório no GitHub e conectado ao projeto local.

```bash
git remote add origin https://github.com/USUARIO/atividade-ns3.git
git branch -M main
git push -u origin main
```

Para autenticação foi utilizado um Personal Access Token (PAT) do GitHub.

---

# Conclusão

Durante a atividade foi possível:

* Instalar e configurar o NS-3.
* Utilizar os bindings Python.
* Executar exemplos do tutorial oficial.
* Modificar parâmetros de rede.
* Criar uma topologia com três nós.
* Implementar comunicação UDP Echo.
* Utilizar Git e GitHub para versionamento do projeto.

Essas atividades permitiram compreender conceitos fundamentais de simulação de redes utilizando o NS-3.

