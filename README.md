# 🎰 Roleta de Imagens

Um jogo de caça-níqueis (slot machine) com interface gráfica feita em Python, usando Tkinter e PIL. Gire a roleta, aposte seu saldo e tente combinar os símbolos para ganhar!

---

## 📸 Preview

> Tela principal com fundo personalizado, slots animados e painel de controle centralizado.

---

## 🚀 Funcionalidades

- 💰 **Depósito de saldo** via caixa de diálogo
- 🎲 **Animação de giro** com 10 frames aleatórios antes do resultado final
- 🍇🍒7️⃣ **3 símbolos** com chances e multiplicadores diferentes
- 🏆 **Sistema de ganhos**: acerte 3 símbolos iguais e multiplique sua aposta
- 🖼️ **Interface visual** com imagens PNG personalizadas e fundo customizável
- ⚠️ **Aviso de saldo zerado** ao ficar sem créditos

---

## 🎮 Símbolos e Multiplicadores

| Símbolo | Multiplicador | Chance de sair |
|---------|:-------------:|:--------------:|
| 🍇 Uva  | 2x            | 60%            |
| 🍒 Cereja | 5x          | 30%            |
| 7️⃣ Sete | 10x           | 10%            |

---

## 🛠️ Tecnologias

- **Python 3**
- **Tkinter** — interface gráfica
- **Pillow (PIL)** — carregamento e exibição de imagens

---

## 📦 Instalação

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/seu-usuario/roleta-de-imagens.git
   cd roleta-de-imagens
   ```

2. **Instale as dependências:**
   ```bash
   pip install pillow
   ```

3. **Adicione os arquivos de imagem:**

   Certifique-se de que a seguinte estrutura de arquivos existe:
   ```
   roleta-de-imagens/
   ├── main.py
   ├── fundo.png          # Imagem de fundo (1920x1080)
   └── imagens/
       ├── uva.png
       ├── cereja.png
       └── sete.png
   ```

4. **Execute o jogo:**
   ```bash
   python main.py
   ```

---

## 🕹️ Como Jogar

1. Clique em **💰 Depositar** e insira o valor que deseja adicionar ao saldo.
2. Digite o **valor da aposta** no campo indicado.
3. Clique em **🎲 Girar Roleta** e aguarde o resultado.
4. Se os **3 slots mostrarem o mesmo símbolo**, você ganha o valor apostado multiplicado pelo prêmio do símbolo!

---

## 📁 Estrutura do Projeto

```
roleta-de-imagens/
├── main.py          # Código principal da aplicação
├── fundo.png        # Imagem de fundo da janela
├── README.md
└── imagens/         # Sprites dos símbolos (150x150 px)
    ├── uva.png
    ├── cereja.png
    └── sete.png
```

---

## 📝 Licença

Este projeto está sob a licença MIT. Sinta-se livre para usar, modificar e distribuir.
