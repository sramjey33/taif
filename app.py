import streamlit as st

st.set_page_config(page_title="Taif Fragrance Finder", page_icon="✨")

# Optional Logo
try:
    st.image("logo.png", width=200)
except:
    pass

st.title("✨ Taif Fragrance Finder ✨")
st.write("Answer a few questions to discover the fragrance that matches your personality.")

# Score system
score = {
    "Fresh": 0,
    "Soft": 0,
    "Romantic": 0,
    "Royal": 0,
    "Bold": 0,
    "Sweet": 0
}

# ---------------- QUESTIONS ---------------- #

gender = st.selectbox(
    "1️⃣ Select your gender",
    ["Male", "Female", "Unisex"]
)

q1 = st.radio(
    "2️⃣ What’s your vibe?",
    [
        "Fresh & energetic",
        "Soft & elegant",
        "Romantic & emotional",
        "Royal & classy",
        "Bold & dominant",
        "Sweet & playful"
    ]
)

q2 = st.radio(
    "3️⃣ Where will you mostly wear it?",
    [
        "College / Office",
        "Casual outings",
        "Dates",
        "Weddings / Special events",
        "Parties / Night events"
    ]
)

q3 = st.radio(
    "4️⃣ Pick a color",
    [
        "Blue / White",
        "Nude / Light Pink",
        "Red / Rose",
        "Gold / Maroon",
        "Black",
        "Peach / Chocolate"
    ]
)

q4 = st.radio(
    "5️⃣ What compliment do you want?",
    [
        "So fresh!",
        "So graceful!",
        "So romantic!",
        "You smell rich!",
        "So powerful!",
        "So addictive!"
    ]
)

q5 = st.radio(
    "6️⃣ When you enter a room you:",
    [
        "Bring cool energy",
        "Bring calm elegance",
        "Bring warmth",
        "Command respect",
        "Own attention",
        "Bring charm"
    ]
)

q6 = st.radio(
    "7️⃣ Choose a scent you like",
    [
        "Lemon / Mint",
        "White flowers",
        "Rose",
        "Oud / Saffron",
        "Strong woods",
        "Vanilla / Chocolate"
    ]
)

q7 = st.radio(
    "8️⃣ Longevity preference",
    [
        "Light & airy",
        "Soft but noticeable",
        "Romantic trail",
        "Strong luxury aura",
        "Intense & long-lasting",
        "Sweet & noticeable"
    ]
)

# ---------------- MAPPING ---------------- #

mapping = {

    # Fresh
    "Fresh & energetic": "Fresh",
    "College / Office": "Fresh",
    "Blue / White": "Fresh",
    "So fresh!": "Fresh",
    "Bring cool energy": "Fresh",
    "Lemon / Mint": "Fresh",
    "Light & airy": "Fresh",

    # Soft
    "Soft & elegant": "Soft",
    "Casual outings": "Soft",
    "Nude / Light Pink": "Soft",
    "So graceful!": "Soft",
    "Bring calm elegance": "Soft",
    "White flowers": "Soft",
    "Soft but noticeable": "Soft",

    # Romantic
    "Romantic & emotional": "Romantic",
    "Dates": "Romantic",
    "Red / Rose": "Romantic",
    "So romantic!": "Romantic",
    "Bring warmth": "Romantic",
    "Rose": "Romantic",
    "Romantic trail": "Romantic",

    # Royal
    "Royal & classy": "Royal",
    "Weddings / Special events": "Royal",
    "Gold / Maroon": "Royal",
    "You smell rich!": "Royal",
    "Command respect": "Royal",
    "Oud / Saffron": "Royal",
    "Strong luxury aura": "Royal",

    # Bold
    "Bold & dominant": "Bold",
    "Parties / Night events": "Bold",
    "Black": "Bold",
    "So powerful!": "Bold",
    "Own attention": "Bold",
    "Strong woods": "Bold",
    "Intense & long-lasting": "Bold",

    # Sweet
    "Sweet & playful": "Sweet",
    "Peach / Chocolate": "Sweet",
    "So addictive!": "Sweet",
    "Bring charm": "Sweet",
    "Vanilla / Chocolate": "Sweet",
    "Sweet & noticeable": "Sweet"
}

# ---------------- RESULT ---------------- #

if st.button("✨ Find My Fragrance"):

    answers = [q1, q2, q3, q4, q5, q6, q7]

    for ans in answers:
        if ans in mapping:
            score[mapping[ans]] += 1

    result = max(score, key=score.get)

    st.divider()
    st.subheader("🔮 Your Fragrance Personality")

    if result == "Fresh":

        st.write(
            "You are someone who brings positive energy wherever you go. "
            "People feel refreshed and comfortable around you, and your presence "
            "is easygoing and uplifting."
        )

        st.write(
            "Fresh fragrances match your light and energetic personality perfectly."
        )

        if gender == "Male":
            st.success("Recommended: CR-7, Jaguar Black, Figo Boss")

        elif gender == "Female":
            st.success("Recommended: Cool Water Women, Blue Ajmal")

        else:
            st.success("Recommended: Signature")

    elif result == "Soft":

        st.write(
            "You are calm, graceful and elegant. Your personality is subtle yet "
            "captivating and people appreciate your quiet confidence."
        )

        st.write(
            "Soft, smooth fragrances enhance your natural elegance."
        )

        if gender == "Male":
            st.success("Recommended: Mysore Sandal, White Musk")

        elif gender == "Female":
            st.success("Recommended: Dove, Blue Lady")

        else:
            st.success("Recommended: White Musk")

    elif result == "Romantic":

        st.write(
            "You are warm, affectionate and emotionally expressive. "
            "Your presence feels intimate and memorable."
        )

        st.write(
            "Romantic floral scents perfectly match your heartfelt personality."
        )

        if gender == "Male":
            st.success("Recommended: Royal Mirage")

        elif gender == "Female":
            st.success("Recommended: Sabaya, Romance, Red Rose")

        else:
            st.success("Recommended: Night Queen")

    elif result == "Royal":

        st.write(
            "You carry yourself with dignity and confidence. "
            "Your aura feels rich, refined and powerful."
        )

        st.write(
            "Luxurious oud fragrances match your royal personality."
        )

        if gender == "Male":
            st.success("Recommended: Sultan, Gucci Oud")

        elif gender == "Female":
            st.success("Recommended: Dubai Gold, Purple Oud Gold")

        else:
            st.success("Recommended: Bakhoor Dubai")

    elif result == "Bold":

        st.write(
            "You are fearless and dominant. "
            "You naturally stand out and people notice your presence."
        )

        st.write(
            "Strong and powerful fragrances reflect your bold personality."
        )

        if gender == "Male":
            st.success("Recommended: Ameer Al Oud, Savage, Afnan 9PM")

        elif gender == "Female":
            st.success("Recommended: Poiizon")

        else:
            st.success("Recommended: Purple Oud Gold")

    else:

        st.write(
            "You are fun, charming and playful. "
            "Your presence brings joy and warmth to people around you."
        )

        st.write(
            "Sweet fragrances match your cheerful and lovable personality."
        )

        if gender == "Male":
            st.success("Recommended: Chocolate Musk")

        elif gender == "Female":
            st.success("Recommended: Venilla Ice, Sweet Dream, Strawberry")

        else:
            st.success("Recommended: Mango")

    st.divider()
    st.info("✨ Powered by Taif Fragrances ✨")