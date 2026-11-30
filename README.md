# EasyRecon

O **EasyRecon** é uma ferramenta de linha de comando que reúne, em um único programa, recursos de reconhecimento utilizados na área de cibersegurança.

O projeto busca oferecer a iniciantes e entusiastas uma experiência intuitiva, reduzindo a barreira de entrada encontrada em ferramentas tradicionais mais abrangentes, como o Nmap.

## Equipe

- **Felipe Dantas de Souza Macedo**
  - Matrícula: 20240011697
  - GitHub: [@felipe-dsm](https://github.com/felipe-dsm)

## Coorte

**Coorte B — online**

## Integração com outras disciplinas

Não se aplica.

## O que esta versão entrega

Nesta versão, o EasyRecon oferece:

- Resolução DNS direta, convertendo um nome de domínio em endereços IPv4.
- Resolução DNS reversa, consultando o registro PTR associado a um endereço IPv4.
- Menu interativo em português.
- Tratamento de erros quando a consulta não retorna resultados.

A versão final cobre o fluxo de DNS. A descoberta de hosts, a varredura de portas, a coleta de banners e o fluxo integrado da proposta inicial ficaram no backlog.

## Requisitos

- Docker com Compose v2 para executar em container ou Python 3 para executar diretamente.
- Acesso à rede para consultas externas. A demonstração com `localhost` usa a configuração local de nomes.

O EasyRecon utiliza somente a biblioteca padrão do Python durante sua execução.

## Como executar

Clone o repositório:

```bash
git clone https://github.com/felipe-dsm/EasyRecon.git
cd EasyRecon
```

Com Docker, construa a imagem e veja uma demonstração de DNS direto e reverso usando endereços locais. O container termina quando a demonstração acaba.

```bash
docker compose up --build
```

Para usar o menu interativo no container recém-construído, rode:

```bash
docker compose run --rm easyrecon --menu
```

Também é possível rodar diretamente com `python3 easyrecon.py`. Escolha `1` para consultar um domínio ou IPv4 e `0` para sair. Para reproduzir a demonstração, use `localhost` e `127.0.0.1`. Para um IP externo, o resultado reverso depende da configuração do resolvedor do sistema e da existência de um registro PTR.

## Como verificar

Em Linux ou macOS, execute na raiz do repositório:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m compileall -q easyrecon.py dns_resolver.py
python -m ruff check .
python -m pytest -q
```

O workflow de CI executa compilação, lint, testes e a demonstração em container nos pushes e pull requests.

## Documentação

- [Proposta do produto](docs/proposta.md)
- [Backlog e quadro do projeto](https://github.com/users/felipe-dsm/projects/2)
- [Registro do uso de inteligência artificial](docs/uso-de-ia.md)
- [Vídeo de apresentação da Sprint 0](https://youtu.be/aFlgH47uOUk)
- [Métricas da Sprint 2](docs/metricas-02.md)
- [Mapa do fluxo de valor](docs/fluxo-de-valor.md)
- [Retrospectiva final](docs/retrospectiva-02.md)
