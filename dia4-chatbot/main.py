# Titulo
# Campo de mensagem para o usuário mandar mensagem
# A cada mensagem que o usuário mandar
    # mostrar a mensagem que o usuário enviou no chat
    # pegar a pergunta e enviar para uma IA responder
    # mostrar a resposta da IA no chat
#python -m streamlit run main.py


# Streamlit
# Flask 
# Django
# FastAPI

#->STREAMLIT<- 
    # apenas com o python, criar o frontend e o backend

# IA: openAI, Gemini, Claude...
    #->OPENAI<-

import streamlit as st
from openai import OpenAI

modelo_ia = OpenAI()  # usa OPENAI_API_KEY automaticamente

st.write("### PUJOL's ChatBot") #markdown


if not "lista_mensagens" in st.session_state:
    st.session_state["lista_mensagens"] = []

texto_usuario = st.chat_input("Digite sua mensagem aqui")

for mensagem in st.session_state["lista_mensagens"]:
    role = mensagem["role"]
    content = mensagem["content"]
    st.chat_message(role).write(content)



if texto_usuario:
    st.chat_message("user").write(texto_usuario)
    mensagem_usuario = {"role": "user", "content": texto_usuario}
    st.session_state["lista_mensagens"].append(mensagem_usuario)

        # Nome
        # user
        # assistant

    # resposta da IA
    resposta_ia = modelo_ia.chat.completions.create(
        messages=st.session_state["lista_mensagens"],
        model="gpt-4o"
    )
    
    texto_resposta_ia = resposta_ia.choices[0].message.content

    # exibir a resposta da IA na tela
    st.chat_message("assistant").write(texto_resposta_ia)
    mensagem_ia = {"role": "assistant", "content": texto_resposta_ia}
    st.session_state["lista_mensagens"].append(mensagem_ia)


    