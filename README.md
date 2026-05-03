# Controle de Níveis de Água

Este projeto foi desenvolvido em Python como atividade prática de programação estruturada.

O objetivo do sistema é simular o monitoramento de um reservatório de água, exibindo mensagens coloridas no terminal conforme o nível atual do reservatório.

## Funcionalidades

- Utiliza uma lista para armazenar os níveis do reservatório;
- Usa a biblioteca `colorama` para exibir mensagens coloridas no terminal;
- Possui função para definir a cor conforme o nível informado;
- Exibe a situação atual do reservatório;
- Restaura o estilo padrão do terminal após a exibição das mensagens.

## Níveis do Reservatório

| Nível | Situação | Cor |
|---|---|---|
| Nível 1 | Muito baixo (crítico) | Vermelho |
| Nível 2 | Baixo | Amarelo |
| Nível 3 | Médio | Verde |
| Nível 4 | Alto | Ciano |
| Nível 5 | Muito alto (alerta) | Azul |

## Estrutura do Código

O código foi organizado da seguinte forma:

- `niveis_reservatorio`: lista com os níveis, mensagens e cores;
- `obter_cor_nivel(nivel)`: função que recebe o nível e retorna a mensagem e a cor correspondente;
- `exibir_status(nivel)`: função que exibe o status do reservatório no terminal;
- `exibir_todos_os_niveis()`: função que mostra todos os níveis como demonstração.

## Biblioteca Utilizada

Este projeto utiliza a biblioteca `colorama`.

Para instalar, execute:

```bash
pip install colorama
