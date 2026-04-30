import tkinter as tk
from tkinter import messagebox, simpledialog
from PIL import Image, ImageTk
import random
import time
import os

class RoletaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("🎰 Roleta de Imagens")
        self.root.geometry("1920x1080")
        self.root.resizable(False, False)

        # ⬇️ Carrega o fundo
        self.bg_image = Image.open("fundo.png").resize((1920, 1080))
        self.bg_photo = ImageTk.PhotoImage(self.bg_image)
        self.bg_label = tk.Label(self.root, image=self.bg_photo)
        self.bg_label.place(x=0, y=0, relwidth=1, relheight=1)

        self.saldo = 0

        self.simbolos = [
            {"nome": "uva", "valor": 2, "chance": 60},
            {"nome": "cereja", "valor": 5, "chance": 30},
            {"nome": "sete", "valor": 10, "chance": 10},
        ]

        self.imagens = self.carregar_imagens("imagens")
        self.total_itens = len(self.simbolos)

        # Frame central com fundo branco aumentado e contorno vermelho
        self.central_frame = tk.Frame(
            root,
            bg="#ffffff",
            bd=5,
            relief="solid",
            highlightbackground="red",
            highlightthickness=3
        )
        self.central_frame.place(relx=0.5, rely=0.5, anchor="center", width=650)

        self.label_saldo = tk.Label(self.central_frame, text="Saldo: R$0", font=("Arial", 22, "bold"), bg="#ffffff", fg="#333333")
        self.label_saldo.pack(pady=15)

        self.btn_depositar = tk.Button(
            self.central_frame,
            text="💰 Depositar",
            command=self.depositar,
            bg="#4CAF50",
            fg="white",
            activebackground="#45a049",
            font=("Arial", 14, "bold"),
            width=12,
            height=1
        )
        self.btn_depositar.pack(pady=8)

        self.label_aposta = tk.Label(self.central_frame, text="Valor da aposta:", bg="#ffffff", fg="#555555", font=("Arial", 18))
        self.label_aposta.pack(pady=(15, 4))
        self.entry_valor = tk.Entry(self.central_frame, font=("Arial", 18), width=8, justify="center")
        self.entry_valor.pack()

        self.slots = [0, 0, 0]
        self.slot_frames = []
        frame_slots = tk.Frame(self.central_frame, bg="#ffffff")
        frame_slots.pack(pady=35)
        for _ in range(3):
            lbl = tk.Label(frame_slots, bg="#ffffff")
            lbl.pack(side="left", padx=30)
            self.slot_frames.append(lbl)

        self.btn_jogar = tk.Button(
            self.central_frame,
            text="🎲 Girar Roleta",
            font=("Arial", 16, "bold"),
            command=self.jogar_roleta,
            bg="#2196F3",
            fg="white",
            activebackground="#1E88E5",
            width=14,
            height=1
        )
        self.btn_jogar.pack(pady=25)

        self.label_resultado = tk.Label(self.central_frame, text="", font=("Arial", 20), bg="#ffffff", fg="#444")
        self.label_resultado.pack()

    def carregar_imagens(self, pasta):
        imagens = []
        for simbolo in self.simbolos:
            nome_arquivo = os.path.join(pasta, f"{simbolo['nome']}.png")
            img = Image.open(nome_arquivo).resize((150, 150))
            imagens.append(ImageTk.PhotoImage(img))
        return imagens

    def depositar(self):
        valor = simpledialog.askinteger("Depósito", "Quanto deseja depositar?")
        if valor and valor > 0:
            self.saldo += valor
            self.atualizar_saldo()
        else:
            messagebox.showinfo("Depósito", "Valor inválido.")

    def atualizar_saldo(self):
        self.label_saldo.config(text=f"Saldo: R${self.saldo}")

    def mostrar_slots(self):
        for i in range(3):
            index = self.slots[i]
            self.slot_frames[i].config(image=self.imagens[index])
            self.slot_frames[i].image = self.imagens[index]

    def escolher_simbolo(self):
        chances = [s["chance"] for s in self.simbolos]
        total = sum(chances)
        r = random.randint(1, total)
        acumulado = 0
        for i, s in enumerate(self.simbolos):
            acumulado += s["chance"]
            if r <= acumulado:
                return i
        return 0

    def jogar_roleta(self):
        valor_str = self.entry_valor.get()

        if not valor_str.isdigit():
            messagebox.showerror("Erro", "Valor da aposta inválido.")
            return

        valor = int(valor_str)
        if valor > self.saldo:
            messagebox.showwarning("Erro", "Saldo insuficiente.")
            return

        self.saldo -= valor
        self.atualizar_saldo()
        self.label_resultado.config(text="🎰 Girando...", fg="#888")
        self.root.update()

        for _ in range(10):
            self.slots = [random.randint(0, self.total_itens - 1) for _ in range(3)]
            self.mostrar_slots()
            self.root.update()
            time.sleep(0.1)

        self.slots = [self.escolher_simbolo() for _ in range(3)]
        self.mostrar_slots()
        self.root.update()

        if self.slots[0] == self.slots[1] == self.slots[2]:
            indice = self.slots[0]
            multiplicador = self.simbolos[indice]["valor"]
            ganho = valor * multiplicador
            self.saldo += ganho
            self.label_resultado.config(text=f"🎉 Ganhou R${ganho} com 3x {self.simbolos[indice]['nome']}!", fg="#388E3C")
        else:
            self.label_resultado.config(text="❌ Não foi dessa vez!", fg="#D32F2F")

        self.atualizar_saldo()

        if self.saldo <= 0:
            messagebox.showinfo("Fim de jogo", "Você ficou sem saldo! Deposite para continuar.")

# Rodar app
if __name__ == "__main__":
    root = tk.Tk()
    app = RoletaApp(root)
    root.mainloop()