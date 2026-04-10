import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="Pour Helena 🌷", layout="centered")

st.title("🌷 La Tulipe Magique d'Helena")

# Personnalisation
color_flower = st.sidebar.color_picker("Choisis la couleur préférée d'Helena", "#FF4B4B")
size = st.sidebar.slider("Taille de la fleur", 0.5, 2.0, 1.0)

def create_tulip(color):
    fig, ax = plt.subplots(figsize=(6, 8))
    ax.set_aspect('equal')
    
    # Dessiner la tige
    ax.plot([0, 0], [-3, 0], color='darkgreen', lw=6, solid_capstyle='round')
    
    # Dessiner les feuilles
    t = np.linspace(0, 1, 100)
    leaf_x = t**2
    leaf_y = -2 + t
    ax.fill_between(leaf_x, -2, leaf_y, color='green', alpha=0.6)
    ax.fill_between(-leaf_x, -2, leaf_y, color='green', alpha=0.6)

    # Dessiner les pétales de la tulipe
    # Pétale gauche
    p1 = plt.Polygon([[-0.5,0], [0,1.5], [-1,1.5], [-0.8,0.5]], color=color, ec="black", lw=1)
    # Pétale droit
    p2 = plt.Polygon([[0.5,0], [0,1.5], [1,1.5], [0.8,0.5]], color=color, ec="black", lw=1)
    # Pétale central
    p3 = plt.Polygon([[-0.6,0], [0.6,0], [0.4,1.8], [-0.4,1.8]], color=color, ec="black", lw=2)
    
    ax.add_patch(p1)
    ax.add_patch(p2)
    ax.add_patch(p3)

    ax.set_xlim(-2, 2)
    ax.set_ylim(-3.5, 2.5)
    ax.axis('off') # On cache les chiffres moches
    return fig

if st.button('✨ Faire éclore la tulipe'):
    st.balloons()
    fig = create_tulip(color_flower)
    st.pyplot(fig)
    st.write(f"### Une tulipe spéciale pour Helena ❤️")
else:
    st.info("Clique sur le bouton pour faire une surprise à Helena.")