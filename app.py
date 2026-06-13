import streamlit as st

st.set_page_config(page_title="For Sidhant ❤️", page_icon="❤️")

# Custom CSS
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #ffb6c1, #ffc0cb, #ffd1dc);
}

/* Center content */
.main-container {
    text-align: center;
    padding-top: 100px;
}

/* Love message */
.love-text {
    font-size: 60px;
    font-weight: bold;
    color: #ff1493;
    text-shadow: 2px 2px 10px white;
    animation: pop 0.8s ease;
}

@keyframes pop {
    0% {transform: scale(0);}
    80% {transform: scale(1.2);}
    100% {transform: scale(1);}
}

/* Hearts */
.heart {
    position: fixed;
    bottom: -50px;
    font-size: 30px;
    animation: floatUp 6s linear infinite;
    opacity: 0.8;
}

@keyframes floatUp {
    0% {
        transform: translateY(0);
        opacity: 1;
    }
    100% {
        transform: translateY(-120vh);
        opacity: 0;
    }
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-container">', unsafe_allow_html=True)

st.title("💖 A Special Surprise 💖")

if st.button("Press Me ❤️"):
    st.success("Notification Sent! 💌")

    st.balloons()

    st.markdown(
        '<div class="love-text">I LOVE YOU SIDHANT ❤️</div>',
        unsafe_allow_html=True
    )

    hearts_html = ""
    positions = [5, 15, 25, 35, 45, 55, 65, 75, 85, 95]

    for i, pos in enumerate(positions):
        hearts_html += f'''
        <div class="heart"
             style="
             left:{pos}%;
             animation-delay:{i*0.4}s;
             font-size:{25 + (i%4)*10}px;">
             ❤️
        </div>
        '''

    st.markdown(hearts_html, unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)