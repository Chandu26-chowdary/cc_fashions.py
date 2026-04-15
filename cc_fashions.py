import streamlit as st
from PIL import Image
import numpy as np
from sklearn.cluster import KMeans
import openai

# --- Setup your OpenAI API key ---
openai.api_key = "YOUR_OPENAI_API_KEY"   # Replace with your actual key

# --- Helper function: detect dominant color ---
def detect_dominant_color(image):
    img = np.array(image)
    pixels = img.reshape((-1, 3))
    pixels = np.float32(pixels)

    kmeans = KMeans(n_clusters=1, random_state=42)
    kmeans.fit(pixels)
    dominant_color = kmeans.cluster_centers_[0].astype(int)
    return tuple(dominant_color)

# --- Prompt builder with multiple style templates ---
def generate_prompt(dominant_color, outfit_number):
    r, g, b = dominant_color
    color_desc = f"colors inspired by RGB({r},{g},{b})"

    styles = [
        "casual chic style with jeans and light layers",
        "business formal style with blazer and trousers",
        "party outfit with bold colors and accessories",
        "sporty athleisure style with sneakers",
        "streetwear style with oversized jacket and trendy cuts",
        "evening glamour style with elegant dress"
    ]

    style_rules = styles[(outfit_number - 1) % len(styles)]

    return (
        f"Full-body fashion outfit {outfit_number} for a person with {color_desc}, "
        f"{style_rules}, realistic studio photo, fashion magazine style."
    )

# --- Streamlit UI ---
st.title("👗 Your AI Personal Stylist")
st.write("Welcome! Snap a photo or upload one to get styled.")

camera_photo = st.camera_input("Take a live photo")
uploaded_file = st.file_uploader("Or upload an image", type=["jpg", "jpeg", "png"])

user_img = None
if camera_photo is not None:
    user_img = Image.open(camera_photo)
elif uploaded_file is not None:
    user_img = Image.open(uploaded_file)

if user_img:
    st.image(user_img, caption="Your photo", use_column_width=True)

    # --- Analyze dominant color ---
    dominant_color = detect_dominant_color(user_img)

    # --- Personalized recommendations ---
    st.subheader("✨ Personalized Style Recommendations")
    r, g, b = dominant_color
    if r > g and r > b:
        st.write("**Colors that suit you:** Navy, teal, charcoal")
        st.write("**Accessories:** Silver jewelry, minimalist watch")
        st.write("**Hairstyle:** Sleek ponytail or layered bob")
    elif g > r and g > b:
        st.write("**Colors that suit you:** Olive, beige, brown")
        st.write("**Accessories:** Wooden bangles, leather belt")
        st.write("**Hairstyle:** Soft waves or natural curls")
    else:
        st.write("**Colors that suit you:** Burgundy, mustard, cream")
        st.write("**Accessories:** Gold jewelry, statement earrings")
        st.write("**Hairstyle:** Voluminous curls or side-swept style")

    # --- Outfit inspirations via DALL·E ---
    st.subheader("👗 Outfit Inspirations")
    for i in range(6):
        prompt = generate_prompt(dominant_color, i+1)
        response = openai.images.generate(
            model="gpt-image-1",   # DALL·E model
            prompt=prompt,
            size="512x512"
        )
        image_url = response.data[0].url
        st.image(image_url, caption=f"Outfit {i+1}", use_column_width=True)
git remote add origin https://github.com/Chandu26-chowdary/cc_fashions.py.git
git branch -M main
git push -u origin main
