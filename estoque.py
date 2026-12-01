"""Sistema simples de estoque - Projeto Integrador UNISA."""
import json
from pathlib import Path

ARQUIVO = Path(__file__).with_name('produtos.json')


def carregar():
    if not ARQUIVO.exists():
        return []
    try:
        dados = json.loads(ARQUIVO.read_text(encoding='utf-8'))
        if not isinstance(dados, list):
            raise ValueError('Formato inválido')
        return dados
    except (json.JSONDecodeError, OSError, ValueError) as erro:
        print(f'Erro ao carregar o arquivo: {erro}')
        raise SystemExit(1)


def salvar(produtos):
    ARQUIVO.write_text(json.dumps(produtos, ensure_ascii=False, indent=2), encoding='utf-8')


def inteiro(mensagem, minimo=0):
    while True:
        try:
            valor = int(input(mensagem))
            if valor < minimo:
                print(f'Informe um número maior ou igual a {minimo}.')
                continue
            return valor
        except ValueError:
            print('Digite um número inteiro válido.')


def localizar(produtos, codigo):
    return next((p for p in produtos if p['codigo'] == codigo), None)


def cadastrar(produtos):
    codigo = inteiro('Código numérico: ', 1)
    if localizar(produtos, codigo):
        print('Código já cadastrado.')
        return
    nome = input('Nome do produto: ').strip()
    if not nome:
        print('Nome não pode estar vazio.')
        return
    quantidade = inteiro('Quantidade: ')
    produtos.append({'codigo': codigo, 'nome': nome, 'quantidade': quantidade})
    salvar(produtos)
    print('Produto cadastrado com sucesso!')


def listar(produtos):
    if not produtos:
        print('Nenhum produto cadastrado.')
        return
    print(f"{'CÓDIGO':<10} {'PRODUTO':<30} {'QUANTIDADE':>10}")
    for p in sorted(produtos, key=lambda item: item['codigo']):
        print(f"{p['codigo']:<10} {p['nome'][:30]:<30} {p['quantidade']:>10}")


def atualizar(produtos):
    produto = localizar(produtos, inteiro('Código do produto: ', 1))
    if not produto:
        print('Produto não encontrado.')
        return
    produto['quantidade'] = inteiro('Nova quantidade: ')
    salvar(produtos)
    print('Quantidade atualizada!')


def excluir(produtos):
    produto = localizar(produtos, inteiro('Código do produto: ', 1))
    if not produto:
        print('Produto não encontrado.')
        return
    if input('Confirmar exclusão (s/n)? ').strip().lower() == 's':
        produtos.remove(produto)
        salvar(produtos)
        print('Produto excluído!')
    else:
        print('Exclusão cancelada.')


def baixo_estoque(produtos):
    limite = inteiro('Limite de estoque baixo: ')
    encontrados = [p for p in produtos if p['quantidade'] <= limite]
    listar(encontrados)


def main():
    produtos = carregar()
    acoes = {'1': cadastrar, '2': listar, '3': atualizar, '4': excluir, '5': baixo_estoque}
    while True:
        print('\n=== CONTROLE DE ESTOQUE ===')
        print('1 - Cadastrar produto\n2 - Listar produtos\n3 - Atualizar quantidade')
        print('4 - Excluir produto\n5 - Verificar estoque baixo\n0 - Sair')
        opcao = input('Escolha uma opção: ').strip()
        if opcao == '0':
            print('Programa encerrado.')
            break
        if opcao not in acoes:
            print('Opção inválida.')
        elif opcao == '2':
            listar(produtos)
        else:
            acoes[opcao](produtos)


if __name__ == '__main__':
    main()
