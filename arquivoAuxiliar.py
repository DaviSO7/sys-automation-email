import pandas as pd
import pyautogui
import time
tabela = pd.read_csv("db_teste_email.csv")

# print(tabela)
time.sleep(3)
print(pyautogui.position())