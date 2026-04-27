import streamlit as st
import time
import json
import os
from collections import Counter
import datetime
import random

# CONFIG
st.set_page_config(page_title="FocoLeve", page_icon="🧠", layout="centered")

# ------------------ BANCO DE DADOS SIMPLES ------------------
DATA_FILE = "dados.json"

def carregar_dados():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {}

def salvar_dados(dados):
    with open(DATA_FILE, "w") as f:
        json.dump(dados, f)

dados = carregar_dados()

# ------------------ ESTILO ------------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(180deg, #fdfbfb, #ebedee);
    font-family: 'Segoe UI', sans-serif;
}

h1, h2, h3 {
    text-align: center;
    color: #4a4a4a;
}

.timer {
    font-size: 60px;
    text-align: center;
    font-weight: bold;
}

.stButton>button {
    background-color: #a18cd1;
    color: white;
    border-radius: 10px;
    height: 45px;
    width: 100%;
}

.stButton>button:hover {
    background-color: #7b6cd9;
}
</style>
""", unsafe_allow_html=True)

# ------------------ INÍCIO ------------------
st.title("🧠 FocoLeve")
st.markdown("### ✨ Bem-vindos!")

nome = st.text_input("Digite seu nome:")

if nome:
    # cria usuário se não existir
    if nome not in dados:
        dados[nome] = {
            "pontos": 0,
            "foco_total": 0,
            "sentimentos": []
        }
        salvar_dados(dados)

    usuario = dados[nome]

    st.success(f"Olá, {nome}! Vamos focar juntos 💛")

    # ------------------ ABAS ------------------
    aba1, aba2, aba3, aba4, aba5, aba6 = st.tabs([
        "⏱️ Foco",
        "⭐ Recompensas",
        "😊 Humor",
        "📊 Evolução",
        "💬 Motivação",
        "🌟 Frase do dia"
    ])

    # ------------------ FOCO ------------------
    with aba1:
        st.header("⏱️ Modo Foco")

        tempo = st.selectbox("Escolha o tempo:", [
            5,10,15,20,25,30,35,40,45,50,55,60
        ])

        if st.button("Iniciar Timer"):
            segundos = tempo * 60
            progresso = st.progress(0)
            timer_texto = st.empty()

            for i in range(segundos):
                restante = segundos - i
                minutos = restante // 60
                seg = restante % 60

                timer_texto.markdown(
                    f"<div class='timer'>⏳ {minutos}:{seg:02d}</div>",
                    unsafe_allow_html=True
                )

                progresso.progress(i / segundos)
                time.sleep(1)

            st.success("🎉 Você concluiu o foco!")

            usuario["pontos"] += 10
            usuario["foco_total"] += tempo

            dados[nome] = usuario
            salvar_dados(dados)

            st.success("⭐ +10 pontos!")

    # ------------------ RECOMPENSAS ------------------
    with aba2:
        st.header("⭐ Suas recompensas")

        st.write(f"Você tem {usuario['pontos']} pontos")

        if usuario["pontos"] >= 200:
            if st.button("📚 Desbloquear biblioteca"):
                usuario["pontos"] -= 200

                dados[nome] = usuario
                salvar_dados(dados)

                st.success("Acesso liberado! 📖")
                st.markdown("[📖 Acessar livros](COLE_AQUI_SEU_LINK_DO_DRIVE)")
        else:
            st.info("Você precisa de 200 pontos")

    # ------------------ HUMOR ------------------
    with aba3:
        st.header("Como você está hoje?")

        humor = st.radio("Escolha:", [
            "😄 Feliz",
            "😐 Neutro",
            "😢 Triste",
            "😰 Ansioso",
            "😴 Cansado"
        ])

        if st.button("Salvar humor"):
            usuario["sentimentos"].append({
                "humor": humor,
                "data": str(datetime.date.today())
            })

            dados[nome] = usuario
            salvar_dados(dados)

            st.success("Registrado!")

    # ------------------ EVOLUÇÃO ------------------
    with aba4:
        st.header("📊 Sua evolução 🚀")

        st.write(f"⏱️ Tempo total focado: {usuario['foco_total']} minutos")
        st.write(f"⭐ Pontos: {usuario['pontos']}")

        if usuario["sentimentos"]:
            lista = [x["humor"] for x in usuario["sentimentos"]]
            mais = Counter(lista).most_common(1)[0][0]

            st.write(f"💭 Humor mais frequente: {mais}")

            contagem = Counter(lista)
            st.bar_chart(contagem)

    # ------------------ MOTIVAÇÃO ------------------
    with aba5:
        st.header("💬 Motivação")

        st.write("Você está indo muito bem, continue! 🚀")

        st.markdown(
            "[🎧 Playlist Motivacional](https://open.spotify.com/playlist/2fmxVDpboTzLaLAfj5ZaQW?si=cdb676682c3e4e9b)"
        )

        st.markdown(
            "[🌿 Playlist Relaxante](https://open.spotify.com/playlist/53HMVj9yQF5S1cGvoPbsGk?si=73f8161815674fd3)"
        )

    # ------------------ FRASE DO DIA ------------------
    with aba6:
        st.header("🌟 Frase do dia")

        frases = [
            "Pequenos passos também são progresso 💛",
            "Você não precisa ser perfeita, só constante.",
            "Hoje é um bom dia para recomeçar.",
            "Seu esforço de hoje é o resultado de amanhã.",
            "Respire, você está indo bem 🌿",
            "Foque em uma coisa por vez.",
            "Você é mais forte do que pensa."
        ]

        frase = random.choice(frases)

        st.success(frase)
