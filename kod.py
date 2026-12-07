import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np

# Ustawienia strony Streamlit
st.set_page_config(page_title="Interaktywny Mikołaj", layout="centered")

st.title("🎄 Interaktywny Generator Mikołaja")
st.write("Dostosuj parametry Mikołaja za pomocą poniższego panelu bocznego!")

# --- PANEL BOCZNY (KONTROLKI) ---
st.sidebar.header("Ustawienia wyglądu")

# 1. Kolor ubrania
kolor_ubrania = st.sidebar.color_picker("Wybierz kolor ubrania Mikołaja", "#D90429")

# 2. Poziom grzeczności (wpływa bezpośrednio na rozmiar worka, prezenty i gwiazdki)
poziom_grzecznosci = st.sidebar.slider("Poziom grzeczności (0 - 100%)", 0, 100, 75, 5)

# Automatyczne wyliczenie rozmiaru worka na podstawie poziomu grzeczności (brak osobnego suwaka)
rozmiar_worka = 0.5 + (poziom_grzecznosci / 100.0) * 1.5

# 3. Suwaki rozmiaru brody i włosów ze skorygowanym zakresem, by nie zasłaniały twarzy
rozmiar_brody = st.sidebar.slider("Rozmiar brody", 0.3, 0.9, 0.6, 0.05)
rozmiar_wlosow = st.sidebar.slider("Rozmiar włosów", 0.3, 0.9, 0.5, 0.05)

# --- GENEROWANIE WYKRESU ---
fig, ax = plt.subplots(figsize=(12, 9), facecolor='#050811')
ax.set_facecolor('#050811')

# 1. TŁO: Ciemne nocne niebo i księżyc
ksiezyc = patches.Circle((9, 6), 1.2, color='#F5E663', zorder=2)
ax.add_patch(ksiezyc)

# Dodanie gwiazdek i śniegu - liczba zależna od poziomu grzeczności
np.random.seed(42)
liczba_gwiazdek = 50 + int(poziom_grzecznosci * 2)
gx = np.random.uniform(-12, 12, liczba_gwiazdek)
gy = np.random.uniform(-4, 9, liczba_gwiazdek)
ax.scatter(gx, gy, color='#FFFFFF', s=np.random.uniform(5, 30, liczba_gwiazdek), alpha=0.85, zorder=2)

# 2. DUŻE CHOINKI W TLE
def rysuj_choinke(x_offset, y_offset, skala):
    pien = patches.Rectangle((x_offset - 0.2*skala, y_offset - 0.8*skala), 0.4*skala, 0.8*skala, color='#4A2C11', zorder=2)
    ax.add_patch(pien)
    for i in range(3):
        szerokosc = 2.0 * skala * (1.0 - i * 0.25)
        wysokosc = 1.5 * skala
        y_dol = y_offset + i * 0.8 * skala
        punkty = [
            [x_offset - szerokosc/2, y_dol],
            [x_offset + szerokosc/2, y_dol],
            [x_offset, y_dol + wysokosc]
        ]
        choinka_warstwa = patches.Polygon(punkty, closed=True, color='#0A361B', zorder=2)
        ax.add_patch(choinka_warstwa)

        snieg_punkty = [
            [x_offset - szerokosc/4, y_dol + wysokosc/3],
            [x_offset + szerokosc/4, y_dol + wysokosc/3],
            [x_offset, y_dol + wysokosc]
        ]
        snieg_warstwa = patches.Polygon(snieg_punkty, closed=True, color='#FFFFFF', alpha=0.7, zorder=3)
        ax.add_patch(snieg_warstwa)

rysuj_choinke(-7.5, -4.5, 1.8)
rysuj_choinke(-5.0, -4.8, 1.4)
rysuj_choinke(5.5, -4.6, 1.7)
rysuj_choinke(7.8, -4.8, 1.3)

# 3. PODŁOŻE
trawa_podloze = patches.Ellipse((0, -8.5), 26, 7, color='#1A3A1A', zorder=1)
gruba_warstwa_sniegu = patches.Ellipse((0, -9.0), 26, 7.5, color='#F0F4F8', zorder=2)
zaspa_l = patches.Ellipse((-6, -4.8), 5, 1.5, color='#E2EAFC', zorder=2)
zaspa_p = patches.Ellipse((6, -4.8), 5, 1.5, color='#E2EAFC', zorder=2)
ax.add_patch(trawa_podloze)
ax.add_patch(gruba_warstwa_sniegu)
ax.add_patch(zaspa_l)
ax.add_patch(zaspa_p)

# 4. NOGI I BUTY MIKOŁAJA
but_lewy = patches.Ellipse((-1.5, -4.8), 1.2, 0.6, color='#1D1A1A', zorder=3)
but_prawy = patches.Ellipse((1.5, -4.8), 1.2, 0.6, color='#1D1A1A', zorder=3)
ax.add_patch(but_lewy)
ax.add_patch(but_prawy)

spodnie_l = patches.Rectangle((-1.8, -4.5), 0.7, 1.2, color=kolor_ubrania, zorder=3)
spodnie_p = patches.Rectangle((1.1, -4.5), 0.7, 1.2, color=kolor_ubrania, zorder=3)
ax.add_patch(spodnie_l)
ax.add_patch(spodnie_p)

futerko_nogawka_l = patches.Rectangle((-1.9, -4.6), 0.9, 0.25, color='#FFFFFF', zorder=4)
futerko_nogawka_r = patches.Rectangle((1.0, -4.6), 0.9, 0.25, color='#FFFFFF', zorder=4)
ax.add_patch(futerko_nogawka_l)
ax.add_patch(futerko_nogawka_r)

# 5. KORPUS I BRZUCH
brzuch = patches.Circle((0, -2.0), 2.5, color=kolor_ubrania, zorder=3)
ax.add_patch(brzuch)

guzik1 = patches.Circle((0, -0.4), 0.15, color='#FFD700', zorder=5)
guzik2 = patches.Circle((0, -1.1), 0.15, color='#FFD700', zorder=5)
ax.add_patch(guzik1)
ax.add_patch(guzik2)

pas = patches.Rectangle((-2.4, -2.5), 4.8, 0.5, color='#1D1A1A', zorder=4)
ax.add_patch(pas)
klamra_zew = patches.Rectangle((-0.5, -2.6), 1.0, 0.7, color='#FFD700', zorder=5)
klamra_wew = patches.Rectangle((-0.3, -2.5), 0.6, 0.5, color='#1D1A1A', zorder=6)
ax.add_patch(klamra_zew)
ax.add_patch(klamra_wew)

# 6. RĘCE I WOREK Z PREZENTAMI (Rozmiar worka zależy tylko od poziomu grzeczności)
reka_lewa = patches.Ellipse((-2.3, -1.5), 1.6, 0.8, angle=30, color=kolor_ubrania, zorder=4)
rekawiczka_lewa = patches.Circle((-2.9, -1.9), 0.4, color='#1D1A1A', zorder=5)
ax.add_patch(reka_lewa)
ax.add_patch(rekawiczka_lewa)

reka_prawa = patches.Ellipse((2.1, -1.2), 1.6, 0.8, angle=-30, color=kolor_ubrania, zorder=4)
rekawiczka_prawa = patches.Circle((2.7, -1.5), 0.4, color='#1D1A1A', zorder=5)
ax.add_patch(reka_prawa)
ax.add_patch(rekawiczka_prawa)

# Przeskalowany worek
worek_width = 2.2 * rozmiar_worka
worek_height = 2.8 * rozmiar_worka
worek = patches.Ellipse((2.5 + worek_width/2, -4.2 + worek_height/2), worek_width, worek_height, angle=15, color='#8B5A2B', zorder=3)
wiazanie_worka = patches.Ellipse((2.9, -1.6), 0.6 * rozmiar_worka, 0.6 * rozmiar_worka, color='#704214', zorder=4)
ax.add_patch(worek)
ax.add_patch(wiazanie_worka)

# Prezent wystający z worka, zależny od poziomu grzeczności
if poziom_grzecznosci > 50:
    prezent = patches.Rectangle((3.2, -1.4), 0.8, 0.8, angle=10, color='#023E8A', zorder=2)
    wstazka = patches.Rectangle((3.55, -1.4), 0.1, 0.8, angle=10, color='#FFD700', zorder=3)
    ax.add_patch(prezent)
    ax.add_patch(wstazka)

# 7. GŁOWA, WŁOSY, BRODA I CZAPKA
glowa = patches.Circle((0, 1.3), 1.1, color='#FFD1A9', zorder=4)
ax.add_patch(glowa)

# Włosy przesunięte lekko na zewnątrz, żeby nie nachodziły na oczy przy skalowaniu
wlosy_lewe = patches.Ellipse((-1.0 - (rozmiar_wlosow * 0.1), 1.4), rozmiar_wlosow, 0.9, angle=20, color='#FFFFFF', zorder=4)
wlosy_prawe = patches.Ellipse((1.0 + (rozmiar_wlosow * 0.1), 1.4), rozmiar_wlosow, 0.9, angle=-20, color='#FFFFFF', zorder=4)
ax.add_patch(wlosy_lewe)
ax.add_patch(wlosy_prawe)

policzek_l = patches.Circle((-0.5, 1.2), 0.2, color='#F08080', alpha=0.6, zorder=5)
policzek_p = patches.Circle((0.5, 1.2), 0.2, color='#F08080', alpha=0.6, zorder=5)
ax.add_patch(policzek_l)
ax.add_patch(policzek_p)

oko_l = patches.Circle((-0.35, 1.5), 0.1, color='#000000', zorder=6)
oko_p = patches.Circle((0.35, 1.5), 0.1, color='#000000', zorder=6)
blysk_l = patches.Circle((-0.32, 1.53), 0.03, color='#FFFFFF', zorder=7)
blysk_p = patches.Circle((0.38, 1.53), 0.03, color='#FFFFFF', zorder=7)
ax.add_patch(oko_l)
ax.add_patch(oko_p)
ax.add_patch(blysk_l)
ax.add_patch(blysk_p)

brew_l = patches.Ellipse((-0.35, 1.7), 0.3, 0.1, angle=10, color='#FFFFFF', zorder=6)
brew_p = patches.Ellipse((0.35, 1.7), 0.3, 0.1, angle=-10, color='#FFFFFF', zorder=6)
ax.add_patch(brew_l)
ax.add_patch(brew_p)

nos = patches.Circle((0, 1.3), 0.18, color='#E76F51', zorder=6)
ax.add_patch(nos)

# Broda z przesunięciem w dół przy zwiększaniu skali, chroniąc nos i oczy
dla_brody = [
    (-0.6, 0.7 - (rozmiar_brody * 0.15)), 
    (0.6, 0.7 - (rozmiar_brody * 0.15)), 
    (-0.3, 0.4 - (rozmiar_brody * 0.2)), 
    (0.3, 0.4 - (rozmiar_brody * 0.2)), 
    (0, 0.1 - (rozmiar_brody * 0.25)), 
    (0, 0.8 - (rozmiar_brody * 0.1)), 
    (-0.8, 0.9 - (rozmiar_brody * 0.1)), 
    (0.8, 0.9 - (rozmiar_brody * 0.1))
]
for x_b, y_b in dla_brody:
    czesc_brody = patches.Circle((x_b, y_b), rozmiar_brody, color='#FFFFFF', zorder=5)
    ax.add_patch(czesc_brody)

was_l = patches.Ellipse((-0.3, 1.1), 0.6, 0.25, angle=-10, color='#FFFFFF', zorder=6)
was_p = patches.Ellipse((0.3, 1.1), 0.6, 0.25, angle=10, color='#FFFFFF', zorder=6)
ax.add_patch(was_l)
ax.add_patch(was_p)

futerko_czapki = patches.Ellipse((0, 2.1), 2.2, 0.5, color='#FFFFFF', zorder=5)
ax.add_patch(futerko_czapki)

punkty_czapki = [[-1.0, 2.2], [1.0, 2.2], [0, 4.0]]
czapa = patches.Polygon(punkty_czapki, closed=True, color=kolor_ubrania, zorder=5)
ax.add_patch(czapa)

pompon = patches.Circle((0, 4.1), 0.35, color='#FFFFFF', zorder=6)
ax.add_patch(pompon)

# 8. NAPISY ZALEŻNE OD GRZECZNOŚCI
napis = "Wesołych Świąt!"
if poziom_grzecznosci < 30:
    napis = "Rózga w drodze! 😈"
elif poziom_grzecznosci > 85:
    napis = "Super Grzeczny! 🎁"

ax.text(0, 7.5, napis, fontsize=28, color='#FFF', fontweight='bold',
        fontstyle='italic', ha='center', va='center',
        bbox=dict(facecolor=kolor_ubrania, alpha=0.8, boxstyle='round,pad=0.5'), zorder=10)

# Ustawienia osi
ax.set_xlim(-12, 12)
ax.set_ylim(-6, 9)
ax.axis('off')

# Wyświetlenie rysunku w Streamlit
plt.tight_layout()
st.pyplot(fig)
