import tkinter as tk

# ----------------- lógica -----------------
acumulo = 0
valor_atual = ""
operador = ""

def clicar_numero(num):
    global valor_atual
    valor_atual += str(num)
    atualizar_display(valor_atual)

def clicar_operador(op):
    global operador, valor_atual, acumulo

    if valor_atual != "":
        calcular()

    operador = op

def calcular():
    global valor_atual, operador, acumulo

    try:
        numero = float(valor_atual)

        if operador == "+":
            acumulo += numero
        elif operador == "-":
            acumulo -= numero
        elif operador == "*":
            acumulo *= numero
        elif operador == "/":
            if numero == 0:
                atualizar_display("Erro")
                valor_atual = ""
                return
            acumulo /= numero
        else:
            # primeira entrada
            acumulo = numero

        atualizar_display(acumulo)
        valor_atual = ""

    except:
        atualizar_display("Erro")
        valor_atual = ""

def limpar():
    global valor_atual, operador, acumulo
    valor_atual = ""
    operador = ""
    acumulo = 0
    atualizar_display("0")

def atualizar_display(valor):
    display_var.set(str(valor))


# ----------------- interface -----------------
janela = tk.Tk()
janela.title("Calculadora")
janela.geometry("300x400")

display_var = tk.StringVar()
display_var.set("0")

display = tk.Entry(janela, textvariable=display_var, font=("Arial", 20), bd=10, relief="ridge", justify="right")
display.pack(fill="both", padx=10, pady=10)

frame = tk.Frame(janela)
frame.pack()

# ----------------- botões -----------------
botoes = [
    ("7", lambda: clicar_numero(7)), ("8", lambda: clicar_numero(8)), ("9", lambda: clicar_numero(9)), ("/", lambda: clicar_operador("/")),
    ("4", lambda: clicar_numero(4)), ("5", lambda: clicar_numero(5)), ("6", lambda: clicar_numero(6)), ("*", lambda: clicar_operador("*")),
    ("1", lambda: clicar_numero(1)), ("2", lambda: clicar_numero(2)), ("3", lambda: clicar_numero(3)), ("-", lambda: clicar_operador("-")),
    ("0", lambda: clicar_numero(0)), ("C", limpar), ("=", calcular), ("+", lambda: clicar_operador("+")),
]

linha = 0
coluna = 0

for texto, comando in botoes:
    botao = tk.Button(frame, text=texto, width=5, height=2, font=("Arial", 14), command=comando)
    botao.grid(row=linha, column=coluna, padx=5, pady=5)

    coluna += 1
    if coluna > 3:
        coluna = 0
        linha += 1

janela.mainloop()