# Automação de Emails

# Passo a Passo
    # Passo 1: Abrir o Email
    # Passo 2: Ler  as informações no banco de dados e enviar um email de acordo com cada pessoa
    # Passo 3: Enviar o email e repetir para cada usuario


import pyautogui
import time
import pandas as pd
import sys
import os
import random
import pyperclip

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def comecarPrograma():
    pyautogui.PAUSE = 1

    # Passo 1: Abrir o Email
    pyautogui.press("win")
    pyautogui.typewrite("chrome")
    pyautogui.press("enter")
    time.sleep(1.5)
    link = "https://mail.google.com/"
    pyautogui.typewrite(link)
    pyautogui.press("enter")
    time.sleep(5)

    # Passo 2: Ler  as informações no banco de dados
    diretorio = os.path.dirname(os.path.abspath(__file__))
    caminho_csv = os.path.join(diretorio, "db_teste_email.csv")

    tabela = pd.read_csv(caminho_csv)
    
    # Passo 3: Enviar o email e repetir para cada usuario
    for pessoa in tabela.index:
        nome = tabela.loc[pessoa, "nome"]   
        email = tabela.loc[pessoa, "email"]
        mensagem = tabela.loc[pessoa, "mensagem"]
        pyautogui.press("c")
        time.sleep(1)
        pyautogui.typewrite(email)
        pyautogui.press("enter")
        pyautogui.press("tab")
        pyperclip.copy(f"Informação para {nome}")
        pyautogui.hotkey("ctrl", "v")
        pyautogui.press("tab")
        pyperclip.copy(mensagem)
        pyautogui.hotkey("ctrl", "v")
        pyautogui.press("tab")
        pyautogui.press("enter")
        time.sleep(random.randint(10, 30))

def fecharPrograma():
    sys.exit()

import customtkinter as ctk
ctk.set_appearance_mode("dark")
app = ctk.CTk()
app.title("Automação de Emails")
app.geometry("600x600")

tituloMenu = ctk.CTkLabel(app, text="Automação de Emails", width=400, height=50, font=("", 30))
tituloMenu.pack(pady=50)
botao_comecar = ctk.CTkButton(app, text="Começar", command=comecarPrograma, width=400, height=50)
botao_comecar.pack(pady=50)
botao_fechar = ctk.CTkButton(app, text="Fechar", command=fecharPrograma, fg_color="red", hover_color="red3", width=400, height=50)
botao_fechar.pack(pady=0)

app.mainloop()
