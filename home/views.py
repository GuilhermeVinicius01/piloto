from datetime import date

from django.http import Http404
from django.shortcuts import render


def index(request):
    contexto = {
        'title': 'Página Inicial',
        'message': 'Este é meu primeiro template Django!',
        'user_name': 'Guilherme'
    }

    return render(request, 'index.html', contexto)


def sobre(request):
    contexto = {
        'title': 'Sobre Nós',
        'message': 'Esta página apresenta informações sobre o projeto.'
    }

    return render(request, 'sobre.html', contexto)


def contato(request):
    contexto = {
        'title': 'Contato',
        'message': 'Entre em contato conosco!'
    }

    return render(request, 'contato.html', contexto)


def ajuda(request):
    contexto = {
        'title': 'Ajuda',
        'message': 'Veja abaixo como usar o site:',
        'topicos': [
            'Use o menu no topo para navegar entre as páginas.',
            'Em Dia da Semana, escolha um número de 1 a 7.',
            'Em Perfil, o nome do usuário vem da URL.',
            'Em Item, clique em um item para ver os detalhes.',
        ],
    }

    return render(request, 'ajuda.html', contexto)


DIAS = ['Segunda-feira', 'Terça-feira', 'Quarta-feira', 'Quinta-feira',
        'Sexta-feira', 'Sábado', 'Domingo']


def dia_semana(request, numero=None):
    if numero is None:
        # sem número na URL: mostra o dia de hoje
        hoje = date.today().weekday()  # 0 = segunda
        message = f'Hoje é {DIAS[hoje]}.'
    else:
        if numero < 1 or numero > 7:
            raise Http404('Número inválido. Use de 1 a 7.')
        message = f'O dia número {numero} da semana é {DIAS[numero - 1]}.'

    contexto = {
        'title': 'Dia da Semana',
        'message': message,
        'numeros': range(1, 8),
    }

    return render(request, 'dia_semana.html', contexto)


def perfil(request, nome='Guilherme'):
    contexto = {
        'title': 'Perfil',
        'nome': nome,
        'message': f'Este é o perfil de {nome}.',
    }

    return render(request, 'perfil.html', contexto)


ITENS = {
    1: {'nome': 'Notebook', 'preco': '3.500,00'},
    2: {'nome': 'Mouse', 'preco': '80,00'},
    3: {'nome': 'Teclado', 'preco': '150,00'},
}


def itens(request):
    contexto = {
        'title': 'Itens',
        'message': 'Lista de itens disponíveis:',
        'itens': ITENS.items(),
    }

    return render(request, 'itens.html', contexto)


def item_detalhe(request, id):
    item = ITENS.get(id)
    if item is None:
        raise Http404('Item não encontrado.')

    contexto = {
        'title': 'Detalhes do Item',
        'id': id,
        'item': item,
    }

    return render(request, 'item_detalhe.html', contexto)