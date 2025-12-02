import streamlit as st

st.set_page_config(page_title="Simple Music App", layout="centered")

st.title("🎵 Simple Music App Demo")

# Demo song library (placeholder paths)
songs = {
    "Lofi Chill": {
        "artist": "DJ Relax",
        "file": "audio/lofi.mp3"
    },
    "Upbeat Pop": {
        "artist": "Sunshine Beats",
        "file": "audio/pop.mp3"
    },
    "Soft Piano": {
        "artist": "Quiet Keys",
        "file": "audio/piano.mp3"
    },
}

st.sidebar.header("🎧 Song Library")
song_choice = st.sidebar.selectbox("Choose a song:", list(songs.keys()))

selected_song = songs[song_choice]

st.subheader(f"Now Playing: **{song_choice}**")
st.write(f"**Artist:** {selected_song['artist']}")

# Audio player (works if audio file exists)
try:
    audio_file = open(selected_song["file"], "rb")
    st.audio(audio_file.read(), format="audio/mp3")
except FileNotFoundError:
    st.warning("Audio file not found. Add your own MP3s in an `audio/` folder.")

st.markdown("---")

st.write("💡 *This is a simple Streamlit demo. Add your own songs and features!*")
