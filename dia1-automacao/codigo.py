#JORNADA PYTHON DIA 1 - AUTOMAÇÕES DE TAREFAS E BOTS
# cadastrar produtos

#BIBLIOTECAS
import pyautogui
import time 

#Developer: Reload Window CASO NAO LEIA

#pyautogui
    #pyautogui.click -> clica
    #pyautogui.write -> escreve
    #pyautogui.press -> aperta uma tecla
    #pyautogui.hotkey ->aperta um atalho

#pausar a cada comando
pyautogui.PAUSE = 0.7 
#variavel para armazenar informacao
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login" 

#PASSOS DO PROGRAMA/LÓGICA DE PROGRAMAÇÃO   25.0
#PASSO 1 - entrar no sistema da empresa
#abrir o navegador
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

#entrar no link
pyautogui.write(link)
pyautogui.press("enter")

pyautogui.click(x=1632, y=209)

#fazer uma pausa maior
pyautogui.sleep(3)#esperar 3 segundos


#PASSO 2 - fazer login
#clicar no campo de email
pyautogui.click(x=649, y=486)
#escrever o email
pyautogui.write("pythonimpressionador@gmail.com")
#dar tab para ir para o outro campo
pyautogui.press("tab")
#escrever a senha
pyautogui.write("suasenhaaqui")
#dar o tab pra clicar no logar
pyautogui.press("tab")
pyautogui.press("enter")
pyautogui.sleep(2.5)


#PASSO 3 - abrir a base de dados
#importar base de dados
import pandas as pd 
tabela = pd.read_csv("produtos.csv")
print(tabela)

#para cada linha da tabela, executar:
for linha in tabela.index: #percorrer linhas/lista com todos os indices da tabela
    #PASSO 4 - cadastrar 1 produto
    #clicar no primeiro produto
    pyautogui.click(x=716, y=335)
    #PRODUTO
    codigo = tabela.loc[linha, "codigo"]
    # preencher o campo
    pyautogui.write(str(codigo))
    # passar para o proximo campo
    pyautogui.press("tab")
    # preencher o campo
    pyautogui.write(str(tabela.loc[linha, "marca"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "tipo"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "categoria"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))
    pyautogui.press("tab")
    pyautogui.write(str(tabela.loc[linha, "custo"]))
    pyautogui.press("tab")
    obs = tabela.loc[linha, "obs"]
    if not pd.isna(obs):
        pyautogui.write(str(tabela.loc[linha, "obs"]))
    pyautogui.press("tab")
    pyautogui.press("enter") # cadastra o produto (botao enviar)
    # dar scroll de tudo pra cima
    pyautogui.scroll(5000)
#PASSO 5 - repetir o passo 4 até acabar a lista de produtos


