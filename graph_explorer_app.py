
import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import folium
from streamlit_folium import st_folium

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Graph Explorer",
    page_icon="🕸️",
    layout="wide"
)

# ---------------- DATA ----------------
PROVINCES = [
    "Aceh", "Sumatera Utara", "Sumatera Barat", "Riau", "Kepulauan Riau",
    "Jambi", "Sumatera Selatan", "Kepulauan Bangka Belitung", "Bengkulu",
    "Lampung", "DKI Jakarta", "Jawa Barat", "Jawa Tengah", "DI Yogyakarta",
    "Jawa Timur", "Banten", "Bali", "Nusa Tenggara Barat",
    "Nusa Tenggara Timur", "Kalimantan Barat", "Kalimantan Tengah",
    "Kalimantan Selatan", "Kalimantan Timur", "Kalimantan Utara",
    "Sulawesi Utara", "Gorontalo", "Sulawesi Tengah", "Sulawesi Barat",
    "Sulawesi Selatan", "Sulawesi Tenggara", "Maluku", "Maluku Utara",
    "Papua", "Papua Barat", "Papua Selatan", "Papua Tengah",
    "Papua Pegunungan", "Papua Barat Daya"
]

# Approximate province coordinates
PROVINCE_COORDS = {
    "Aceh": [4.6951, 96.7494],
    "Sumatera Utara": [2.1154, 99.5451],
    "Sumatera Barat": [-0.7399, 100.8000],
    "Riau": [0.2933, 101.7068],
    "Kepulauan Riau": [3.9457, 108.1429],
    "Jambi": [-1.6101, 103.6131],
    "Sumatera Selatan": [-3.3194, 103.9144],
    "Kepulauan Bangka Belitung": [-2.7411, 106.4406],
    "Bengkulu": [-3.5778, 102.3464],
    "Lampung": [-4.5586, 105.4068],
    "DKI Jakarta": [-6.2088, 106.8456],
    "Jawa Barat": [-6.9039, 107.6186],
    "Jawa Tengah": [-7.1500, 110.1403],
    "DI Yogyakarta": [-7.7956, 110.3695],
    "Jawa Timur": [-7.5361, 112.2384],
    "Banten": [-6.4058, 106.0640],
    "Bali": [-8.4095, 115.1889],
    "Nusa Tenggara Barat": [-8.6529, 117.3616],
    "Nusa Tenggara Timur": [-8.6574, 121.0794],
    "Kalimantan Barat": [-0.2788, 111.4753],
    "Kalimantan Tengah": [-1.6815, 113.3824],
    "Kalimantan Selatan": [-3.0926, 115.2838],
    "Kalimantan Timur": [0.5387, 116.4194],
    "Kalimantan Utara": [3.0731, 116.0414],
    "Sulawesi Utara": [0.6247, 123.9750],
    "Gorontalo": [0.6999, 122.4467],
    "Sulawesi Tengah": [-1.4300, 121.4456],
    "Sulawesi Barat": [-2.8441, 119.2321],
    "Sulawesi Selatan": [-3.6688, 119.9741],
    "Sulawesi Tenggara": [-4.1449, 122.1746],
    "Maluku": [-3.2385, 130.1453],
    "Maluku Utara": [1.5709, 127.8088],
    "Papua": [-4.2699, 138.0804],
    "Papua Barat": [-1.3361, 133.1747],
    "Papua Selatan": [-7.0000, 139.5000],
    "Papua Tengah": [-3.5000, 136.0000],
    "Papua Pegunungan": [-4.0000, 139.0000],
    "Papua Barat Daya": [-0.9000, 131.2500]
}

# ---------------- GRAPH FUNCTIONS ----------------
def create_graph(graph_condition, graph_direction):
    """Create a sample connected or disconnected graph."""
    graph_class = nx.DiGraph if graph_direction == "Directed" else nx.Graph
    graph = graph_class()

    if graph_condition == "Connected":
        graph.add_edges_from([
            (1, 2), (2, 3), (3, 4),
            (4, 1), (1, 3)
        ])
    else:
        graph.add_edges_from([
            (1, 2), (3, 4)
        ])
        graph.add_node(5)

    return graph


def show_graph(graph):
    fig, ax = plt.subplots(figsize=(7, 4.5))
    position = nx.spring_layout(graph, seed=42)

    nx.draw_networkx(
        graph,
        pos=position,
        ax=ax,
        with_labels=True,
        node_size=1700,
        node_color="#DCE8F5",
        edge_color="#52677D",
        font_size=12,
        font_weight="bold",
        arrows=graph.is_directed(),
        arrowsize=20
    )

    ax.set_axis_off()
    fig.tight_layout()
    st.pyplot(fig)
    plt.close(fig)


# ---------------- SIDEBAR ----------------
st.sidebar.title("🌐 Graph Explorer")
st.sidebar.caption("Explore profiles, graphs, and Indonesian provinces.")
page = st.sidebar.radio(
    "Navigation",
    ["Profile", "Graph", "City Map"],
    label_visibility="collapsed"
)

st.sidebar.divider()
st.sidebar.caption("Graph Explorer • Student Project")


# ---------------- PROFILE PAGE ----------------
if page == "Profile":
    st.title("User Profiles")
    st.write("Meet the users of Graph Explorer.")

    profiles = [
        ("User 1", "A student who loves mathematics."),
        ("User 2", "Interested in graphs and technology."),
        ("User 3", "Enjoys exploring cities and maps.")
    ]

    columns = st.columns(3)

    for column, (name, description) in zip(columns, profiles):
        with column:
            with st.container(border=True):
                st.markdown(
                    f"<div style='text-align:center; font-size:64px;'>👤</div>",
                    unsafe_allow_html=True
                )
                st.subheader(name)
                st.write(description)
                st.button(
                    f"View {name}",
                    key=f"profile_{name}",
                    use_container_width=True
                )


# ---------------- GRAPH PAGE ----------------
elif page == "Graph":
    st.title("Graph Visualization")
    st.write("Choose the graph settings to see how its vertices are connected.")

    left, right = st.columns([1, 1.7], gap="large")

    with left:
        st.subheader("Graph Settings")

        graph_condition = st.selectbox(
            "Choose graph connectivity",
            ["Connected", "Disconnected"],
            help=(
                "Connected: every pair of vertices has a path between them. "
                "Disconnected: at least one pair has no path between them."
            )
        )

        graph_direction = st.selectbox(
            "Choose graph type",
            ["Undirected", "Directed"]
        )

        st.info(
            "A connected graph has a path between every pair of vertices. "
            "A disconnected graph has at least two components."
        )

    graph = create_graph(graph_condition, graph_direction)

    with right:
        st.subheader(f"{graph_condition} {graph_direction} Graph")
        show_graph(graph)

        if nx.is_weakly_connected(graph) if graph.is_directed() else nx.is_connected(graph):
            st.success("This graph is connected.")
        else:
            st.warning("This graph is disconnected.")

        st.write(f"**Number of vertices:** {graph.number_of_nodes()}")
        st.write(f"**Number of edges:** {graph.number_of_edges()}")


# ---------------- CITY MAP PAGE ----------------
elif page == "City Map":
    st.title("Indonesia City Map")
    st.write(
        "Select one or more provinces in Indonesia to explore the questions."
    )

    selected_provinces = st.multiselect(
        "Choose provinces",
        options=PROVINCES,
        placeholder="Select provinces..."
    )

    st.divider()

    # Create interactive map
    indonesia_map = folium.Map(
        location=[-2.5, 118],
        zoom_start=5,
        tiles="OpenStreetMap"
    )

    if selected_provinces:
        st.subheader("Your Selected Provinces")

        st.write(", ".join(selected_provinces))

        # Add markers for selected provinces
        for province in selected_provinces:
            lat, lon = PROVINCE_COORDS[province]

            folium.Marker(
                location=[lat, lon],
                popup=province,
                tooltip=province,
                icon=folium.Icon(
                    color="blue",
                    icon="info-sign"
                )
            ).add_to(indonesia_map)

        st.subheader("Questions")

        question_type = st.selectbox(
            "Choose a question",
            [
                "General information",
                "Compare selected provinces",
                "Graph connection"
            ]
        )

        if question_type == "General information":
            st.write(
                f"You selected {len(selected_provinces)} province(s): "
                f"{', '.join(selected_provinces)}."
            )

        elif question_type == "Compare selected provinces":
            if len(selected_provinces) >= 2:
                st.write(
                    "Compare the characteristics of these provinces: "
                    f"{', '.join(selected_provinces)}."
                )
            else:
                st.warning("Select at least two provinces to compare.")

        elif question_type == "Graph connection":
            st.write(
                "Imagine each selected province as a vertex. "
                "How would you connect these provinces in a graph?"
            )

    else:
        st.info("Select at least one province to display the questions.")

    st.subheader("Interactive Map of Indonesia")

    st_folium(
        indonesia_map,
        width=None,
        height=550,
        use_container_width=True
    )
