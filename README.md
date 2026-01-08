# Sistema de Controle de Estoque

Este é um sistema simples de controle de estoque desenvolvido com o framework Django. Ele permite o gerenciamento de produtos, categorias, fornecedores e o registro de movimentações de entrada e saída.

## Requisitos

*   Python 3.8+

## Configuração e Instalação

Siga as instruções abaixo de acordo com o seu sistema operacional.

---

### Para Linux ou macOS

1.  **Clone o repositório (ou descompacte o projeto)**
    Navegue até o local onde deseja salvar o projeto e clone o repositório.
    ```bash
    git clone <url-do-repositorio>
    cd <nome-do-diretorio-do-projeto>
    ```

2.  **Crie e ative o ambiente virtual (venv)**
    Um ambiente virtual isola as dependências do seu projeto.
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
    Após ativar, você verá `(venv)` no início do seu prompt de comando.

3.  **Instale as dependências**
    Instale todos os pacotes necessários que estão listados no arquivo `requirements.txt`.
    ```bash
    pip install -r requirements.txt
    ```

4.  **Aplique as migrações do banco de dados**
    Este comando cria as tabelas no banco de dados necessárias para a aplicação.
    ```bash
    python3 manage.py migrate
    ```

---

### Para Windows

1.  **Clone o repositório (ou descompacte o projeto)**
    Navegue até o local onde deseja salvar o projeto e clone o repositório.
    ```bash
    git clone <url-do-repositorio>
    cd <nome-do-diretorio-do-projeto>
    ```

2.  **Crie e ative o ambiente virtual (venv)**
    Um ambiente virtual isola as dependências do seu projeto.
    ```bash
    python -m venv venv
    venv\Scripts\activate
    ```
    Após ativar, você verá `(venv)` no início do seu prompt de comando.

3.  **Instale as dependências**
    Instale todos os pacotes necessários que estão listados no arquivo `requirements.txt`.
    ```bash
    pip install -r requirements.txt
    ```

4.  **Aplique as migrações do banco de dados**
    Este comando cria as tabelas no banco de dados necessárias para a aplicação.
    ```bash
    python manage.py migrate
    ```

---

## Executando a Aplicação

Com o ambiente virtual ativado e as dependências instaladas, inicie o servidor de desenvolvimento do Django.

```bash
# Para Linux/macOS
python3 manage.py runserver

# Para Windows
python manage.py runserver
```

O servidor estará rodando e a aplicação estará acessível no seu navegador através do seguinte endereço:

**[http://127.0.0.1:8000/](http://127.0.0.1:8000/)**
