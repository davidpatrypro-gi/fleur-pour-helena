import streamlit as st
import matplotlib.pyplot as plt
import numpy as np
import random

st.set_page_config(page_title="Le Bouquet d'Helena 🌷", layout="centered")

st.title("💐 Le Bouquet Magique d'Helena")

# Personnalisation dans la barre latérale
color_flower = st.sidebar.color_picker("Couleur principale", "#FF4B4B")
num_flowers = st.sidebar.slider("Nombre de tulipes dans le bouquet", 1, 15, 14)

def draw_single_tulip(ax, x_offset, color, scale, angle):
    # Tige avec une légère inclinaison (angle)
    tige_x = [x_offset, x_offset + angle]
    tige_y = [-3, 0]
    ax.plot(tige_x, tige_y, color='darkgreen', lw=4, solid_capstyle='round', zorder=1)
    
    # Pétales (on ajuste la position selon l'offset et l'inclinaison)
    tip_x = x_offset + angle
    
    # Pétale gauche
    p1 = plt.Polygon([[tip_x-0.4*scale, 0], [tip_x, 1.2*scale], [tip_x-0.8*scale, 1.2*scale], [tip_x-0.6*scale, 0.4*scale]], 
                     color=color, ec="black", lw=1, zorder=3)
    # Pétale droit
    p2 = plt.Polygon([[tip_x+0.4*scale, 0], [tip_x, 1.2*scale], [tip_x+0.8*scale, 1.2*scale], [tip_x+0.6*scale, 0.4*scale]], 
                     color=color, ec="black", lw=1, zorder=3)
    # Pétale central
    p3 = plt.Polygon([[tip_x-0.5*scale, 0], [tip_x+0.5*scale, 0], [tip_x+0.3*scale, 1.5*scale], [tip_x-0.3*scale, 1.5*scale]], 
                     color=color, ec="black", lw=1.5, zorder=4)
    
    ax.add_patch(p1)
    ax.add_patch(p2)
    ax.add_patch(p3)

def create_bouquet(n, base_color):
    fig, ax = plt.subplots(figsize=(8, 8))
    ax.set_aspect('equal')
    
    for i in range(n):
        # On varie légèrement la couleur pour chaque fleur
        r, g, b = plt.matplotlib.colors.to_rgb(base_color)
        variation = random.uniform(-0.15, 0.15)
        new_color = (max(0, min(1, r + variation)), max(0, min(1, g + variation)), max(0, min(1, b + variation)))
        
        # Position, taille et inclinaison aléatoire
        x_pos = random.uniform(-1.5, 1.5)
        flower_scale = random.uniform(0.7, 1.2)
        tilt = x_pos * 0.3 # Les fleurs sur les côtés penchent vers l'extérieur
        
        draw_single_tulip(ax, x_pos, new_color, flower_scale, tilt)

    ax.set_xlim(-3, 3)
    ax.set_ylim(-3.5, 3)
    ax.axis('off')
    return fig

if st.button('✨ Créer un bouquet pour Helena'):
    st.balloons()
    fig = create_bouquet(num_flowers, color_flower)
    st.pyplot(fig)
    st.write(f"### Un bouquet de {num_flowers} tulipes pour égayer ta journée, Petit Coeur ! ❤️")
else:
    st.info("Choisis le nombre de fleurs et clique pour composer le bouquet.")
