# Validador e Gerador de CPF

Oi! 👋 Conheça os dois programas que eu fiz em Python para trabalhar com CPF:

✅ **Validador:** você digita um CPF e ele diz se é verdadeiro ou não.

🎲 **Gerador:** ele cria CPFs de teste para você usar à vontade.

## 🔎 Como cada programa funciona

### Como o validador confere o CPF?

Ele refaz a conta dos dois últimos números e vê se bate com os que você digitou. Se bater, o CPF é válido! Se faltar número, sobrar número ou forem todos iguais (tipo `111.111.111-11`), ele avisa. ❌

### Como o gerador cria um CPF?

Ele sorteia os nove primeiros números, faz a mesma conta do validador para descobrir os dois últimos e junta tudo. Por isso, todo CPF que ele cria passa no validador! ✅ Você escolhe quantos quer gerar e pode pedir mais quantas vezes quiser. 🎲

> [!NOTE]
> 📚 Fiz este projeto no curso para praticar Python e lógica de programação, e quis deixá-lo em português por ser algo do Brasil. 🇧🇷
> 📚 I built this project during my course to practice Python and programming logic. I kept it in Portuguese because it's something from Brazil. 🇧🇷

> [!IMPORTANT]
> O validador **não inventa** CPFs, ele só **confere** os que você digita. Para criar CPFs de teste, use o gerador.
>
> Os CPFs do gerador são números sorteados, **só para testes**: não use em cadastros ou documentos de verdade.

## 🚀 Como usar

Você só precisa ter o **Python 3** instalado. Não tem? [Baixe o Python no site oficial](https://www.python.org/downloads/). 🐍

**1️⃣ Baixe o projeto:** clique no botão verde **Code** aqui em cima e depois em **Download ZIP**. Descompacte a pasta. (Se você usa Git, pode usar `git clone` também.)

**2️⃣ Abra o terminal dentro da pasta** (no VS Code: **Terminal → Novo Terminal**).

**3️⃣ Escolha qual programa rodar:**

```bash
python validador_cpf.py
```

```bash
python gerador_cpf.py
```

> [!TIP]
> No Mac ou no Linux, se o comando `python` não funcionar, tente `python3` no lugar.

Para sair, responda **n** quando o programa perguntar se você quer continuar (isso vale para ambos). 👋

## ✅ Validador de CPF

Rode o programa, digite um CPF e veja o resultado. Pode digitar **com ou sem** pontos e traço. 😉

Se o CPF for válido, o programa mostra os dois últimos números que calculou e avisa que o CPF é válido. ✅

Se estiver errado, ele explica o motivo e deixa você tentar de novo. Veja um exemplo:

```text
Validador de CPF
Digite um CPF: 111.111.111-11

CPF inválido, seu CPF é composto apenas por dígitos idênticos.

Digite um CPF:
```

Ele também avisa quando falta número, quando sobra número ou quando os dois últimos números não batem com a conta. ❌

Nesse último caso, ele mostra os dois últimos números que você digitou ao lado dos que calculou, para você ver onde está a diferença. 🔍

## 🎲 Gerador de CPF

Rode o programa e diga **quantos CPFs** você quer. Ele sorteia os números e mostra todos na tela, só com os números, sem pontos e traço (o validador aceita assim mesmo). 😉

Depois, ele pergunta se você quer gerar mais. A conversa funciona assim:

```text
Gerador de CPF (apenas para testes)
Quantos CPFs você deseja gerar? 3
(os 3 CPFs sorteados aparecem aqui)
Deseja gerar mais CPFs? [S]im ou [N]ão: n
Até a próxima.
```

Se você digitar algo que não é um número, ou zero, ele avisa e pergunta de novo:

```text
Quantos CPFs você deseja gerar? abc
Quantidade inválida, digite um número inteiro maior que zero.
Quantos CPFs você deseja gerar?
```

> [!TIP]
> Quer testar os dois programas juntos? Gere um CPF e cole no validador. Ele sempre vai dizer que é válido! ✅ (A única exceção, bem rara, está explicada logo abaixo, nas limitações.)

## ⚠️ Conheça as limitações deste projeto

Este é um projeto de estudo, então ele tem alguns limites:

- 🔤 **Ele ignora letras e símbolos.** Antes de conferir, o programa apaga tudo que não é número. Então, se você digitar `111.111.abc111-12`, ele considera só os números e não avisa que havia letras no meio.
- 🎲 **O gerador pode, muito raramente, criar um CPF que o validador recusa.** Se os nove primeiros números sorteados forem todos iguais (uma chance em cem milhões), o CPF sai com todos os números iguais, e o validador rejeita esse tipo.
- 🔢 **O gerador mostra os CPFs sem pontos e traço.** Dá para colar no validador assim mesmo, mas eles não aparecem no formato `000.000.000-00`.
- 🔁 **Código repetido.** Como o foco da atividade eram laços e condicionais, não usei funções, e por isso a conta dos dois últimos números aparece mais de uma vez.

## ✨ O que eu pratiquei

Neste projeto eu treinei:

- 🔁 Laços `while` e `for`, com `break` e `continue`
- 🪆 Laço dentro de laço (a pergunta "deseja continuar?" dentro do laço principal)
- 🔀 Condicionais e validação do que a pessoa digita
- 🧹 Expressão regular (`re.sub`) para limpar o CPF digitado
- ✂️ Métodos de texto, como `strip()`, `lower()` e `isdecimal()`
- 🍰 Fatiamento de texto (`cpf[:9]`)
- ⚡ Operação ternária, como em `digito_1 = digito_1 if digito_1 <= 9 else 0`
- 💬 F-strings para montar as mensagens
- 🎲 O módulo `random` para sortear números
- 🏷️ Boas práticas de nomes de variáveis e comentários