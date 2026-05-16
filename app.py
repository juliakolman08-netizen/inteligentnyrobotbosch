import streamlit as st
import time
import random

# ==========================================
# KONFIGURACJA WIZUALNA (Styl Premium Bosch)
# ==========================================
st.set_page_config(
    page_title="Bosch AgroDrill - Smart Guard v3.0", 
    layout="centered",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    .main-title { font-size: 38px !important; font-weight: 800; color: #005691; text-align: center; margin-bottom: 0px; }
    .subtitle { font-size: 16px !important; text-align: center; color: #555; margin-bottom: 30px; font-style: italic; }
    .section-header { font-size: 22px !important; font-weight: 700; color: #222; margin-top: 20px; margin-bottom: 15px; }
    .robot-screen { background-color: #1e1e1e; color: #00ff00; font-family: 'Courier New', monospace; padding: 15px; border-radius: 8px; margin: 10px 0px; }
    </style>
""", unsafe_allow_html=True)

st.markdown('<p class="main-title">⚙️ AgroDrill Guard v3.0 — Animacja Live</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Projekt na konkurs "Okiełznać AI" — Cyfrowy Bliźniak w Działaniu</p>', unsafe_allow_html=True)

# ==========================================
# GLOBALNA BAZA WIEDZY W CHMURZE
# ==========================================
CHMURA_ROSLIN = {
    "Strefa Umiarkowana (np. Polska, Niemcy)": {
        "Róża ogrodowa": {"glebokosc": 40, "szerokosc": 40, "uwagi": "Wymaga spulchnionej gleby, uważać na korzenie."},
        "Jabłoń (drzewko)": {"glebokosc": 60, "szerokosc": 80, "uwagi": "Głęboki pionowy wykop, podsypać kompostem."},
        "Borówka amerykańska": {"glebokosc": 35, "szerokosc": 60, "uwagi": "Wymaga kwaśnego podłoża, płytki ale szeroki dół."}
    },
    "Strefa Śródziemnomorska (np. Hiszpania, Włochy)": {
        "Drzewo Oliwne": {"glebokosc": 70, "szerokosc": 90, "uwagi": "Gleba kamienista, wymagany wysoki moment obrotowy wiertła."},
        "Lawenda wąskolistna": {"glebokosc": 25, "szerokosc": 30, "uwagi": "Lekki, płytki wykop, wysokie nasłonecznienie."},
        "Drzewko Cytrusowe": {"glebokosc": 50, "szerokosc": 70, "uwagi": "Wymaga gleby przepuszczalnej, dobrze napowietrzonej."}
    }
}

# System pamięci aplikacji
if "bateria_1" not in st.session_state: st.session_state.bateria_1 = 100
if "bateria_2" not in st.session_state: st.session_state.bateria_2 = 95
if "aktywna_bateria" not in st.session_state: st.session_state.aktywna_bateria = 1
if "baza_offline" not in st.session_state: st.session_state.baza_offline = None
if "wybrana_strefa" not in st.session_state: st.session_state.wybrana_strefa = None
if "autoryzacja_baterii" not in st.session_state: st.session_state.autoryzacja_baterii = False

# Panel boczny
st.sidebar.header("🛠️ Panel Kontrolny IT / OT")
status_sieci = st.sidebar.radio("Status łączności z siecią WAN:", ["Statystyki OK (Online)", "Utrata sygnału (Offline)"])

if st.sidebar.button("⚡ Zużyj 25% prądu"):
    if st.session_state.aktywna_bateria == 1 and st.session_state.bateria_1 > 0:
        st.session_state.bateria_1 = max(0, st.session_state.bateria_1 - 25)
    elif st.session_state.aktywna_bateria == 2 and st.session_state.bateria_2 > 0:
        st.session_state.bateria_2 = max(0, st.session_state.bateria_2 - 25)

if st.sidebar.button("🔄 Resetuj system"):
    st.session_state.bateria_1 = 100
    st.session_state.bateria_2 = 95
    st.session_state.aktywna_bateria = 1
    st.session_state.baza_offline = None
    st.session_state.wybrana_strefa = None
    st.session_state.autoryzacja_baterii = False
    st.rerun()

if st.session_state.bateria_1 == 0 and st.session_state.aktywna_bateria == 1:
    st.session_state.autoryzacja_baterii = True

# ETAP 1
st.markdown('<p class="section-header">Etap 1: Inicjalizacja i Inteligentna Geolokalizacja</p>', unsafe_allow_html=True)
if st.session_state.baza_offline is None:
    if status_sieci == "Utrata sygnału (Offline)":
        st.error("❌ ODPORNOŚĆ SYSTEMU: Robot jest offline. Nie można pobrać bazy.")
    else:
        st.session_state.wybrana_strefa = "Strefa Umiarkowana (np. Polska, Niemcy)"
        if st.button("📥 Zsynchronizuj i pobierz bazę danych roślin do pamięci Edge"):
            with st.spinner("Pobieranie danych..."): time.sleep(1)
            st.session_state.baza_offline = CHMURA_ROSLIN[st.session_state.wybrana_strefa]
            st.rerun()
else:
    st.info(f"📍 **Profil klimatyczny zablokowany:** {st.session_state.wybrana_strefa}")

# ETAP 2: ANIMOWANA AKCJA ROBOTA
if st.session_state.baza_offline is not None:
    st.markdown('<p class="section-header">Etap 2: Autonomiczne Wiercenie Otworów (Robot w Akcji!)</p>', unsafe_allow_html=True)
    
    if status_sieci == "Utrata sygnału (Offline)":
        st.warning("📡 TRYB ODPORNOŚCI: Brak sygnału. Robot działa autonomicznie dzięki bazie offline.")
        
    wybrana_roslina = st.selectbox("Wybierz profil rośliny do zasadzenia:", list(st.session_state.baza_offline.keys()))
    specyfikacja = st.session_state.baza_offline[wybrana_roslina]
    
    col_g, col_s = st.columns(2)
    with col_g: st.metric(label="📐 Docelowa GŁĘBOKOŚĆ wykopu", value=f"{specyfikacja['glebokosc']} cm")
    with col_s: st.metric(label="📐 Docelowa SZEROKOŚĆ wykopu", value=f"{specyfikacja['szerokosc']} cm")
    
    st.write("---")
    st.write("**Ustawienia ramienia i wiertła przed startem:**")
    wibracje = st.slider("Wibracje na wrzecionie wiertła (mm/s) - ustaw poniżej 5", 1.0, 8.0, 2.4, step=0.1)
    
    # --- TUTAJ JEST NASZA ANIMACJA ROBOTA W AKCJI ---
    if st.button("🚀 URUCHOM ROBOTA W TERENIE", type="primary"):
        if wibracje > 5.5:
            st.error("🚨 ALERT AI: Wykryto twardy kamień! Awaryjne zatrzymanie silnika robota, aby zapobiec złamaniu wiertła.")
        else:
            # Okienko podglądu live (jak ekran techniczny robota)
            placeholder_akcji = st.empty()
            pasek_postepu = st.progress(0)
            
            target_depth = specyfikacja['glebokosc']
            
            # Pętla animująca kopanie centymetr po centymetrze
            for cm in range(1, target_depth + 1):
                # Prosta animacja obracającego się wiertła (zmieniające się znaczki)
                ramka_animacji = "▓|▒|░" if cm % 2 == 0 else "░|▒|▓"
                
                # Dynamiczny podgląd tekstowy
                placeholder_akcji.markdown(f"""
                <div class="robot-screen">
                🤖 <b>STATUS ROBOTA: W TRAKCIE PRACY (LIVE)</b><br>
                🔨 Narzędzie: Wiertło Świdrowe Bosch Pro<br>
                🌀 Obroty silnika: 450 RPM [STATUS: STABILNY]<br>
                ⛏️ Postęp wiercenia: {cm} cm / {target_depth} cm<br>
                <br>
                &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;[Ramię Robota]<br>
                &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;||<br>
                &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;||<br>
                ⚙️⚙️⚙️⚙️==({ramka_animacji})==⚙️⚙️⚙️⚙️ (Wiertło w glebie)<br>
                ░░░░░░░░░░░░░░░░░░░░░░░░░ (Poziom ziemi)
                </div>
                """, unsafe_allow_html=True)
                
                # Aktualizacja paska postępu
                pasek_postepu.progress(int((cm / target_depth) * 100))
                time.sleep(0.06) # Prędkość animacji
                
            # Efekt końcowy (sukces)
            placeholder_akcji.markdown(f"""
            <div class="robot-screen" style="color: #00ff00; border: 2px solid #00ff00;">
            ✅ <b>MISJA ZAKOŃCZONA SUKCESEM</b><br>
            📍 Roślina: {wybrana_roslina}<br>
            📐 Wykonano otwór: {specyfikacja['glebokosc']} cm x {specyfikacja['szerokosc']} cm<br>
            🔋 Status narzędzia: Gotowe do kolejnego zadania.
            </div>
            """, unsafe_allow_html=True)
            st.success(f"Sukces! Wykop dla rośliny '{wybrana_roslina}' jest gotowy do sadzenia.")

# ETAP 3
if st.session_state.baza_offline is not None:
    st.markdown('<p class="section-header">Etap 3: System Smart GreenEnergy (Zarządzanie Zasilaniem)</p>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    with c1: st.metric(label="🔋 Bateria 1 (Główna)", value=f"{st.session_state.bateria_1}%")
    with c2: st.metric(label="🔋 Bateria 2 (Zapasowa - Solar ☀️)", value=f"{st.session_state.bateria_2}%")
    
    if st.session_state.autoryzacja_baterii:
        if status_sieci == "Statystyki OK (Online)":
            st.warning("📱 **POWIADOMIENIE PUSH W APLIKACJI WŁAŚCICIELA**")
            if st.button("✅ Autoryzuj i przełącz na zasilanie solarne", type="primary"):
                st.session_state.aktywna_bateria = 2
                st.session_state.autoryzacja_baterii = False
                st.rerun()
        else:
            st.error("🚨 KRYTYCZNA ANOMALIA INFRASTRUKTURALNA: Bateria 0% + Brak Sieci. Robot przechodzi w stan hibernacji.")