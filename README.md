# Sistema Simplificado de Controle de Estoque
Projeto Integrador — Laboratório de Programação — UNISA.

## Requisitos
Python 3.9 ou superior. Não necessita bibliotecas externas.

## Executar
Abra um terminal nesta pasta e execute:

```bash
python estoque.py
```

No Windows, se necessário, use `py estoque.py`.

## Funcionalidades
1. Cadastrar produto com código único, nome e quantidade.
2. Listar produtos.
3. Atualizar quantidade.
4. Excluir produto com confirmação.
5. Listar produtos com quantidade menor ou igual ao limite informado.

O arquivo `produtos.json` é criado automaticamente ao cadastrar o primeiro produto. Não apague esse arquivo se quiser manter os dados.

## Limitações
Sistema local, monousuário, sem login e sem interface gráfica. Destina-se a uso didático e pequenos controles simples.

## Testes
Execute `python -m unittest test_estoque.py -v`.
