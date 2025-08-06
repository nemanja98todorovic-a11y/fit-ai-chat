
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Fit AI Chat", layout="centered")

st.title("🏋️‍♂️ Fit AI Chat – Tvoj lični AI trener")
st.markdown("Unesi svoje podatke da dobiješ personalizovani plan treninga i ishrane.")

with st.form("user_data_form"):
    pol = st.selectbox("Pol", ["Muško", "Žensko"])
    godine = st.number_input("Godine", min_value=12, max_value=80, value=25)
    visina = st.number_input("Visina (cm)", min_value=100, max_value=250, value=175)
    tezina = st.number_input("Trenutna težina (kg)", min_value=30, max_value=200, value=80)
    cilj = st.selectbox("Cilj", ["Mršavljenje", "Dobijanje mišićne mase", "Definicija"])
    nivo = st.selectbox("Nivo aktivnosti", ["Početnik", "Srednji", "Napredni"])
    submitted = st.form_submit_button("Kreiraj moj plan")

if submitted:
    st.subheader("📅 Plan treninga za tebe")
    dani = ["Ponedeljak", "Utorak", "Sreda", "Četvrtak", "Petak", "Subota", "Nedelja"]
    treninzi = [
        "Full body vežbe – čučnjevi, sklekovi, iskoraci",
        "Kardio – brzo hodanje ili traka 30 min",
        "Odmor / istezanje",
        "Gornji deo tela – ramena, leđa, ruke",
        "Kardio – bicikl ili orbitrek 40 min",
        "Donji deo tela – noge, gluteus",
        "Odmor / šetnja u prirodi"
    ]
    df_trening = pd.DataFrame({"Dan": dani, "Trening": treninzi})
    st.table(df_trening)

    st.subheader("🥗 Plan ishrane za jedan dan")
    obroci = ["Doručak", "Užina", "Ručak", "Užina", "Večera"]
    primeri = [
        "Ovsene pahuljice sa jogurtom i borovnicama",
        "Šaka badema i jabuka",
        "Grilovana piletina, kinoja, brokoli",
        "Proteinski šejk",
        "Tuna salata sa maslinovim uljem"
    ]
    kalorije = [350, 200, 600, 250, 400]
    df_ishrana = pd.DataFrame({"Obrok": obroci, "Primer": primeri, "Kalorije": kalorije})
    st.table(df_ishrana)
