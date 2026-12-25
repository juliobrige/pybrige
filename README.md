# PyBrige

[![PyPI](https://img.shields.io/pypi/v/pybrige.svg)](https://pypi.org/project/pybrige/)
[![Testes](https://github.com/juliobrige/pybrige/actions/workflows/python-tests.yml/badge.svg)](https://github.com/juliobrige/pybrige/actions)
[![Licença: MIT](https://img.shields.io/badge/license-MIT-green.svg)](https://github.com/juliobrige/pybrige/blob/main/LICENSE)

Utilitários para programadores Python: configuração, logging, retry, JSON, texto e uma CLI para publicar pacotes.

## Instalação

Requer Python 3.10 ou superior.

```bash
pip install pybrige
pip install "pybrige[cli]"  # para os comandos build e upload
```

## Exemplo

```python
from pybrige import setup_logging, retry, timer

setup_logging(colors=True)

@retry(tries=3, delay=1)
@timer()
def fetch_data():
    return {"ok": True}

fetch_data()
```

## Funcionalidades

- **Configuração:** `load_env`, `EnvSpec`, `VarSpec`
- **Logging:** `setup_logging`
- **Decorators:** `@retry`, `@timer`
- **JSON:** `read_json`, `write_json`, `append_json_line`
- **Texto:** `slugify`, `camel_to_snake`, `extract_emails`, `extract_urls`
- **Moçambique:** `validate_bi` (verifica o formato do BI)

## CLI

```bash
pybrige version patch      # incrementa a versão no pyproject.toml
pybrige build --clean      # cria o wheel e o sdist
pybrige upload --dry-run   # só verifica os pacotes
pybrige upload             # envia para o TestPyPI
pybrige upload -r pypi     # envia para o PyPI
```

## English

PyBrige is a small toolkit for Python developers: environment config, logging, retry and timing decorators, JSON and text helpers, and a CLI to build and publish packages. Requires Python 3.10+.

## Licença

[MIT](https://github.com/juliobrige/pybrige/blob/main/LICENSE)
