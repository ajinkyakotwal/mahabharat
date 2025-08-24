import streamlit as st

# Short stories for characters
stories = {
    "Shantanu": "Shantanu was the king of Hastinapur and father of Bhishma.",
    "Ganga": "Ganga was the river goddess and Shantanu’s first wife, mother of Bhishma.",
    "Bhishma": "Bhishma was the grand elder of the Kuru dynasty, who took a vow of celibacy.",
    "Satyavati": "Satyavati was Shantanu’s second wife, mother of Vyasa.",
    "Chitrangada": "Chitrangada was the son of Satyavati and Shantanu, who died young.",
    "Vichitravirya": "Vichitravirya, son of Shantanu and Satyavati, married Ambika and Ambalika.",
    "Vyasa": "Vyasa, son of Satyavati, composed the Mahabharata.",
    "Ambika": "Ambika was wife of Vichitravirya, mother of Dhritarashtra.",
    "Ambalika": "Ambalika was wife of Vichitravirya, mother of Pandu.",
    "Dhritarashtra": "Dhritarashtra was the blind king of Hastinapur, father of 100 Kauravas.",
    "Pandu": "Pandu was younger brother of Dhritarashtra, father of the Pandavas.",
    "Gandhari": "Gandhari, wife of Dhritarashtra, gave birth to 100 sons including Duryodhana.",
    "Kunti": "Kunti, wife of Pandu, mother of Yudhishthira, Bhima, Arjuna, and Karna.",
    "Madri": "Madri, wife of Pandu, mother of Nakula and Sahadeva.",
    "Yudhishthira": "Yudhishthira, eldest Pandava, known for truthfulness.",
    "Bhima": "Bhima, second Pandava, known for great strength.",
    "Arjuna": "Arjuna, third Pandava, unmatched archer.",
    "Karna": "Karna, son of Kunti before her marriage, great warrior allied with Duryodhana.",
    "Nakula": "Nakula, son of Madri, one of the Pandavas.",
    "Sahadeva": "Sahadeva, son of Madri, youngest Pandava.",
    "Duryodhana": "Duryodhana, eldest Kaurava, enemy of the Pandavas.",
    "Dushasana": "Dushasana, brother of Duryodhana, infamous for Draupadi’s insult.",
    "Subhadra": "Subhadra, sister of Krishna, wife of Arjuna, mother of Abhimanyu.",
    "Draupadi": "Draupadi, common wife of the five Pandavas.",
    "Abhimanyu": "Abhimanyu, son of Arjuna and Subhadra, heroic warrior killed in Kurukshetra."
}

# Story flow steps (progressive reveal)
story_steps = [
    "Shantanu",
    "Shantanu -> Ganga; Shantanu -> Bhishma;",
    "Shantanu -> Satyavati;",
    "Satyavati -> Chitrangada; Satyavati -> Vichitravirya; Satyavati -> Vyasa;",
    "Vichitravirya -> Ambika; Vichitravirya -> Ambalika;",
    "Ambika -> Dhritarashtra; Ambalika -> Pandu;",
    "Dhritarashtra -> Gandhari;",
    "Gandhari -> Duryodhana; Gandhari -> Dushasana;",
    "Pandu -> Kunti; Pandu -> Madri;",
    "Kunti -> Yudhishthira; Kunti -> Bhima; Kunti -> Arjuna; Kunti -> Karna;",
    "Madri -> Nakula; Madri -> Sahadeva;",
    "Arjuna -> Subhadra; Arjuna -> Draupadi;",
    "Subhadra -> Abhimanyu;"
]

# Initialize session state
if "step" not in st.session_state:
    st.session_state.step = 0
if "show_intro" not in st.session_state:
    st.session_state.show_intro = True  # Intro visible at start

# Function to build the Graphviz graph up to current step
def build_graph():
    graph = """
    digraph G {
        rankdir=LR;
        node [shape=circle, style=filled, color=lightblue, 
              fontsize=8, width=0.5, height=0.5, fixedsize=true];
        edge [arrowsize=0.5];
    """
    for i in range(st.session_state.step + 1):
        graph += story_steps[i] + "\n"
    graph += "}"
    return graph

# Show intro paragraph only if show_intro is True
if st.session_state.show_intro:
    st.markdown("""
    <p style='font-size:14px'>
    <b>Mahabharata</b> is a classic Indian epic. The characters and information displayed here 
    are based on public domain sources.
    </p>
    <h3>About Indian Epics</h3>
    <p style='font-size:14px'>
    Indian epics like the <b>Mahabharata</b> and <b>Ramayana</b> have inspired generations 
    through stories of valor, morality, and wisdom. These epics teach timeless lessons 
    about duty, ethics, and human nature.
    </p>
    <p style='font-size:12px; color:red;'>
    ⚠️ Warning: The architecture and information displayed here is based on public domain 
    sources and free APIs. There may be inaccuracies, and this portal should not be considered fully authoritative.
    </p>
    <hr>
    """, unsafe_allow_html=True)

# Reveal button (on top)
if st.session_state.step < len(story_steps) - 1:
    if st.button("➡ Reveal Next"):
        st.session_state.step += 1
        st.session_state.show_intro = False  # Hide intro immediately after first click
else:
    if st.button("🔄 Restart & Part-2 Coming!"):
        st.session_state.step = 0
        st.session_state.show_intro = True  # Show intro again on restart
        st.markdown("<p style='color:green; font-size:14px'><b>PART-2 is coming soon with more interesting animations and features! Current version uses free APIs.</b></p>", unsafe_allow_html=True)

# Layout: Graph left, story right
col1, col2 = st.columns([2, 1])  # Graph takes 2/3, story takes 1/3

# Show graph
with col1:
    graph = build_graph()
    st.graphviz_chart(graph)

# Show short story of newly revealed characters on right
with col2:
    new_nodes = story_steps[st.session_state.step].replace(";", "").replace("->", " ").split()
    for n in new_nodes:
        if n in stories:
            st.markdown(f"<p style='font-size:12px'><b>{n}:</b> {stories[n]}</p>", unsafe_allow_html=True)
