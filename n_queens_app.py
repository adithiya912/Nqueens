import streamlit as st
import time

# ── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="N-Queens Visualizer",
    page_icon="♛",
    layout="wide",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    .main { background: #1a1a2e; }
    section[data-testid="stSidebar"] { background: #16213e; }
    section[data-testid="stSidebar"] * { color: #e0e0e0 !important; }
    h1, h2, h3 { color: #f5c518 !important; }
    .stButton > button {
        border-radius: 4px;
        font-size: 22px !important;
        padding: 4px 2px !important;
        min-height: 52px !important;
        line-height: 1 !important;
        transition: all 0.15s;
    }
    .solution-btn button { text-align: left !important; }
    div[data-testid="column"] { padding: 1px !important; }
    .status-box {
        padding: 12px 18px;
        border-radius: 8px;
        margin: 8px 0;
        font-weight: 600;
        font-size: 15px;
    }
</style>
""", unsafe_allow_html=True)

# ── Piece Definitions ─────────────────────────────────────────────────────────
PIECES = {
    "♕ Queen":  "♛",
    "♗ Bishop": "♗",
    "♖ Rook":   "♜",
    "♘ Knight": "♞",
}

PIECE_DESCRIPTIONS = {
    "♕ Queen":  "Attacks rows, columns & diagonals — the hardest puzzle.",
    "♗ Bishop": "Attacks diagonals only.",
    "♖ Rook":   "Attacks rows & columns only.",
    "♘ Knight": "Attacks in an L-shape — uniquely non-linear!",
}

# ── Attack Logic ──────────────────────────────────────────────────────────────
def attacks(piece, r1, c1, r2, c2):
    if (r1, c1) == (r2, c2):
        return False
    dr, dc = abs(r1 - r2), abs(c1 - c2)
    if   piece == "♕ Queen":  return r1 == r2 or c1 == c2 or dr == dc
    elif piece == "♗ Bishop": return dr == dc
    elif piece == "♖ Rook":   return r1 == r2 or c1 == c2
    elif piece == "♘ Knight": return (dr, dc) in {(1, 2), (2, 1)}
    return False

def is_safe_placement(placement, col, row, piece):
    """Check if row is safe in column col given existing placements."""
    for c, r in enumerate(placement[:col]):
        if r >= 0 and attacks(piece, r, c, row, col):
            return False
    return True

# ── Solver ────────────────────────────────────────────────────────────────────
def find_all_solutions(n, piece):
    placement = [-1] * n
    solutions = []
    def bt(col):
        if col == n:
            solutions.append(placement[:])
            return
        for row in range(n):
            if is_safe_placement(placement, col, row, piece):
                placement[col] = row
                bt(col + 1)
                placement[col] = -1
    bt(0)
    return solutions

# ── Board HTML Renderer ───────────────────────────────────────────────────────
def board_html(n, placement, symbol, highlight=None, size=58):
    """
    placement: list[int] where placement[col]=row (-1 = empty)
    highlight: (row, col) cell to highlight in blue
    """
    placed_cells = {(placement[c], c) for c in range(len(placement)) if placement[c] >= 0}
    
    html = (
        '<div style="display:inline-block;border:3px solid #8B4513;'
        'box-shadow:0 4px 20px rgba(0,0,0,0.5);border-radius:4px;overflow:hidden;">'
    )
    for r in range(n):
        html += '<div style="display:flex;">'
        for c in range(n):
            light = (r + c) % 2 == 0
            bg    = "#F0D9B5" if light else "#B58863"
            extra = ""
            content = ""

            if highlight and (r, c) == highlight:
                bg = "#3498db"

            if (r, c) in placed_cells:
                content = (
                    f'<span style="font-size:{size-12}px;line-height:1;'
                    f'text-shadow:1px 1px 3px rgba(0,0,0,0.4);">{symbol}</span>'
                )
                if highlight and (r, c) == highlight:
                    bg = "#27ae60"

            html += (
                f'<div style="width:{size}px;height:{size}px;background:{bg};'
                f'display:flex;align-items:center;justify-content:center;{extra}">'
                f'{content}</div>'
            )
        html += '</div>'
    html += '</div>'
    return html

# ── Session State ─────────────────────────────────────────────────────────────
DEFAULTS = {
    "solutions":      [],
    "selected_sol":   None,
    "sim_done":       False,
    "manual_pieces":  set(),
    "manual_n":       8,
    "display_board":  None,
}
for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚡ N-Queens Visualizer")
    st.divider()

    n = st.slider("📏 Board Size (N×N)", min_value=4, max_value=10, value=8)
    piece = st.selectbox("♟ Piece Type", list(PIECES.keys()))
    st.caption(PIECE_DESCRIPTIONS[piece])
    st.divider()

    mode = st.radio("🎮 Mode", ["🤖 Simulation", "✍️ Manual"])
    st.divider()

    if "Simulation" in mode:
        speed = st.select_slider(
            "⚡ Simulation Speed",
            options=["Slow", "Medium", "Fast", "Instant"],
            value="Medium"
        )
        DELAYS = {"Slow": 0.45, "Medium": 0.15, "Fast": 0.03, "Instant": 0}
        delay = DELAYS[speed]
    else:
        st.markdown("**Manual Mode Tips:**\n"
                    "- Click any cell to place/remove a piece\n"
                    "- 🟢 Green = valid piece placement\n"
                    "- 🔴 Red = this piece causes a conflict\n"
                    "- Try to place all N pieces with no conflicts!")

    st.divider()
    st.caption("Built with Streamlit · Backtracking Algorithm")

# ── Main Header ───────────────────────────────────────────────────────────────
symbol = PIECES[piece]
st.markdown(f"# ♛ N-Queens Visualizer")
st.markdown(
    f"Place **{n}** `{piece}` pieces on a **{n}×{n}** board so that **no two pieces attack each other**."
)

# ═════════════════════════════════════════════════════════════════════════════
# SIMULATION MODE
# ═════════════════════════════════════════════════════════════════════════════
if "Simulation" in mode:
    col_board, col_sols = st.columns([3, 2])

    with col_board:
        st.subheader(f"Board  ({n}×{n})")
        board_ph  = st.empty()
        status_ph = st.empty()

        init_placement = st.session_state.display_board or ([-1] * n)
        board_ph.markdown(board_html(n, init_placement, symbol), unsafe_allow_html=True)

        b1, b2 = st.columns(2)
        with b1:
            run_btn   = st.button("🔍 Find All Solutions", type="primary", use_container_width=True)
        with b2:
            reset_btn = st.button("↺ Reset", use_container_width=True)

        if reset_btn:
            st.session_state.solutions    = []
            st.session_state.selected_sol = None
            st.session_state.sim_done     = False
            st.session_state.display_board = None
            st.rerun()

        if run_btn:
            placement = [-1] * n
            found     = []
            step      = [0]

            def visualize(col):
                if col == n:
                    found.append(placement[:])
                    board_ph.markdown(board_html(n, placement, symbol), unsafe_allow_html=True)
                    status_ph.success(f"✅ Solution **#{len(found)}** found!")
                    if delay > 0:
                        time.sleep(delay * 3)
                    return
                for row in range(n):
                    if is_safe_placement(placement, col, row, piece):
                        placement[col] = row
                        step[0] += 1
                        if delay > 0 or step[0] % 100 == 0:
                            board_ph.markdown(
                                board_html(n, placement, symbol, highlight=(row, col)),
                                unsafe_allow_html=True
                            )
                            status_ph.info(
                                f"🔍 Trying col **{col+1}**, row **{row+1}**…  "
                                f"({len(found)} solution{'s' if len(found)!=1 else ''} so far)"
                            )
                            if delay > 0:
                                time.sleep(delay)
                        visualize(col + 1)
                        placement[col] = -1

            if speed == "Instant":
                with st.spinner("Computing all solutions…"):
                    found = find_all_solutions(n, piece)
            else:
                visualize(0)

            st.session_state.solutions     = found
            st.session_state.sim_done      = True
            st.session_state.selected_sol  = 0 if found else None
            st.session_state.display_board = found[0] if found else [-1]*n
            board_ph.markdown(
                board_html(n, found[0] if found else [-1]*n, symbol),
                unsafe_allow_html=True
            )
            if found:
                status_ph.success(f"🎉 Done!  Found **{len(found)}** distinct solution{'s' if len(found)!=1 else ''}.")
            else:
                status_ph.error("❌ No solutions exist for this configuration.")

        # Show selected solution on board
        if st.session_state.selected_sol is not None and st.session_state.solutions:
            sol = st.session_state.solutions[st.session_state.selected_sol]
            board_ph.markdown(board_html(n, sol, symbol), unsafe_allow_html=True)

    with col_sols:
        st.subheader(f"Solutions  ({len(st.session_state.solutions)})")

        if not st.session_state.solutions and not st.session_state.sim_done:
            st.info("▶ Press **Find All Solutions** to start the backtracking algorithm.")
        elif not st.session_state.solutions:
            st.warning("No valid solutions exist for this piece & board size combination.")
        else:
            st.success(f"**{len(st.session_state.solutions)}** solution(s) found!")
            st.caption("Click any solution to display it on the board.")
            sol_container = st.container(height=500)
            with sol_container:
                for i, sol in enumerate(st.session_state.solutions):
                    is_sel = (st.session_state.selected_sol == i)
                    label  = f"{'✓ ' if is_sel else ''}  Solution #{i+1}   [{', '.join(str(r+1) for r in sol)}]"
                    if st.button(label, key=f"sol_{i}",
                                 type="primary" if is_sel else "secondary",
                                 use_container_width=True):
                        st.session_state.selected_sol  = i
                        st.session_state.display_board = sol
                        st.rerun()

# ═════════════════════════════════════════════════════════════════════════════
# MANUAL MODE
# ═════════════════════════════════════════════════════════════════════════════
else:
    if st.session_state.manual_n != n:
        st.session_state.manual_pieces = set()
        st.session_state.manual_n      = n

    pieces = st.session_state.manual_pieces

    # Compute conflicts & attacked squares
    plist     = list(pieces)
    conflicts = set()
    for i, (r1, c1) in enumerate(plist):
        for (r2, c2) in plist[i+1:]:
            if attacks(piece, r1, c1, r2, c2):
                conflicts.add((r1, c1))
                conflicts.add((r2, c2))

    attacked = set()
    for (pr, pc) in pieces:
        if (pr, pc) not in conflicts:
            for r in range(n):
                for c in range(n):
                    if (r, c) not in pieces and attacks(piece, pr, pc, r, c):
                        attacked.add((r, c))

    col_board, col_info = st.columns([4, 1])

    with col_board:
        st.subheader(f"Board  ({n}×{n})  — click to place / remove")
        st.caption("🟢 Highlighted piece = valid  |  🔴 Red piece = conflict  |  · = attacked square")

        for r in range(n):
            ui_cols = st.columns(n)
            for c in range(n):
                with ui_cols[c]:
                    has_piece   = (r, c) in pieces
                    is_conflict = (r, c) in conflicts
                    is_attacked = (r, c) in attacked
                    light       = (r + c) % 2 == 0

                    if has_piece:
                        label = symbol
                        btype = "primary"
                    elif is_attacked:
                        label = "·"
                        btype = "secondary"
                    else:
                        label = " "
                        btype = "secondary"

                    if st.button(label, key=f"m_{r}_{c}",
                                 type=btype, use_container_width=True):
                        if has_piece:
                            st.session_state.manual_pieces.discard((r, c))
                        else:
                            st.session_state.manual_pieces.add((r, c))
                        st.rerun()

    with col_info:
        st.subheader("Status")
        count = len(pieces)

        if count == 0:
            st.info("Click cells\nto place pieces!")
        elif conflicts:
            st.error(f"❌ Conflict!\n{len(conflicts)//2} pair(s)\nattacking.")
        elif count == n:
            st.success(f"🎉 Solved!\n{n}/{n} pieces,\nno conflicts!")
            st.balloons()
        else:
            remaining = n - count
            st.info(f"🔵 {count}/{n}\npieces placed.\n{remaining} to go!")

        st.divider()
        st.markdown(f"**Placed:** {count}")
        if conflicts:
            st.markdown(f"**Conflicts:** {len(conflicts)//2}")

        st.divider()
        if st.button("🗑️ Clear", use_container_width=True):
            st.session_state.manual_pieces = set()
            st.rerun()

        if st.button("💡 Hint\n(show solution)", use_container_width=True):
            sols = find_all_solutions(n, piece)
            if sols:
                sol = sols[0]
                st.session_state.manual_pieces = {(sol[c], c) for c in range(n)}
                st.rerun()
            else:
                st.error("No solutions exist!")

        if st.button("🔀 Random\nsolution", use_container_width=True):
            import random
            sols = find_all_solutions(n, piece)
            if sols:
                sol = random.choice(sols)
                st.session_state.manual_pieces = {(sol[c], c) for c in range(n)}
                st.rerun()
            else:
                st.error("No solutions!")
