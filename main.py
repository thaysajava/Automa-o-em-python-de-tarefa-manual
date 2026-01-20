import pyautogui
import time

pyautogui.PAUSE = 0.5

pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
pyautogui.click(x=1061, y=574)


pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")
time.sleep(3)
pyautogui.click(x=855, y=404)

## para limpar oq ja esta salvo na area de login - esta desativado pois eu acabei excluindo a senha salva para funcionar melhor
##pyautogui.doubleClick()
##time.sleep(2)
##pyautogui.doubleClick()
##pyautogui.press("delete")


pyautogui.write("thaysajava@gmail.com")
pyautogui.press("tab")


pyautogui.write("senha")
pyautogui.press("tab")
pyautogui.press("enter")
time.sleep(2)

import pandas as pd

tabela = pd.read_csv("produtos.csv")

for linha in tabela.index:
    pyautogui.click(x=846, y=292)
    codigo = tabela.loc[linha, "codigo"]
    pyautogui.write(str(codigo))
    pyautogui.press("tab")

    marca = tabela.loc[linha, "marca"]
    pyautogui.write(str(marca))
    pyautogui.press("tab")

    tipo = tabela.loc[linha, "tipo"]
    pyautogui.write(str(tipo))
    pyautogui.press("tab")

    categoria = tabela.loc[linha, "categoria"]
    pyautogui.write(str(categoria))
    pyautogui.press("tab")

    pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))
    pyautogui.press("tab")
    
    custo = tabela.loc[linha, "custo"]
    pyautogui.write(str(custo))
    pyautogui.press("tab")

    obs = tabela.loc[linha, "obs"]
    if not pd.isna(obs):
        pyautogui.write(str(tabela.loc[linha, "obs"]))
    pyautogui.press("tab")
    pyautogui.press("enter")

    pyautogui.press("home")
