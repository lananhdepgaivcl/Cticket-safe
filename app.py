
import streamlit as st
import secrets

# =========================
# PAGE CONFIGURATION
# =========================
st.set_page_config(
    page_title="CTicket Safe",
    page_icon="🎟️",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================
# CUSTOM DESIGN
# =========================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #080D19;
    color: #F4F6FC;
}

.block-container {
    max-width: 1150px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

.hero {
    background: linear-gradient(120deg, #172747 0%, #29205A 55%, #632B68 100%);
    padding: 48px 45px;
    border-radius: 24px;
    border: 1px solid #45416F;
    margin-bottom: 28px;
}

.hero-tag {
    color: #C5B5FF;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 3px;
}

.hero h1 {
    color: white;
    font-size: 48px;
    font-weight: 800;
    margin: 15px 0 8px 0;
}

.hero p {
    color: #D5D8EC;
    font-size: 16px;
}

.section-card {
    background: #121C30;
    border: 1px solid #293957;
    border-radius: 16px;
    padding: 22px;
    margin: 12px 0;
}

.small-label {
    color: #9EACCA;
    font-size: 12px;
    letter-spacing: 1.5px;
    font-weight: 700;
}

.ticket-code {
    background: #1D2A43;
    color: #BBA7FF;
    border: 1px dashed #8D78D6;
    border-radius: 12px;
    padding: 18px;
    font-size: 23px;
    font-weight: 800;
    text-align: center;
    letter-spacing: 2px;
}

div[data-testid="stMetric"] {
    background: #121C30;
    border: 1px solid #293957;
    border-radius: 14px;
    padding: 16px;
}

.stButton > button {
    background: linear-gradient(90deg, #7548DC, #A44DAB);
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 700;
    min-height: 45px;
}

.stButton > button:hover {
    border: 1px solid #C3A9FF;
    color: white;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
    border-bottom: 1px solid #293957;
}

.stTabs [data-baseweb="tab"] {
    color: #AEBBD3;
    font-weight: 700;
}

.stTabs [aria-selected="true"] {
    color: #C3A9FF !important;
}

label {
    color: #DCE3F3 !important;
}

hr {
    border-color: #293957;
}

.footer {
    text-align: center;
    color: #7887A4;
    font-size: 12px;
    margin-top: 55px;
}
</style>
""", unsafe_allow_html=True)


# =========================
# DEMO DATABASE
# =========================
if "tickets" not in st.session_state:
    st.session_state.tickets = {
        "CT-1001": {
            "tier": "CAT 1",
            "face_value": 3500000,
            "holder": "",
            "status": "Active",
            "id_binding": False
        },
        "CT-1002": {
            "tier": "CAT 2",
            "face_value": 2500000,
            "holder": "",
            "status": "Used",
            "id_binding": False
        },
        "CT-1003": {
            "tier": "CAT 1",
            "face_value": 3500000,
            "holder": "Alex Nguyen",
            "status": "Active",
            "id_binding": True
        }
    }

tickets = st.session_state.tickets
TRANSFER_FEE = 20000


def money(value):
    return f"{value:,.0f} VND"


def status_message(ticket):
    if ticket is None:
        return "Ticket code not found."
    if ticket["status"] == "Used":
        return "This ticket has already been used."
    if ticket["status"] == "Voided":
        return "This ticket has been cancelled after transfer."
    return None


# =========================
# HERO SECTION
# =========================
st.markdown("""
<div class="hero">
    <div class="hero-tag">CTICKET · TICKET SECURITY SYSTEM</div>
    <h1>Safe to Pass On.<br>Hard to Fake.</h1>
    <p>
        A smarter concert ticket experience.
        Verify tickets, transfer securely and prevent duplicate entry.
    </p>
</div>
""", unsafe_allow_html=True)


# =========================
# OVERVIEW
# =========================
active_count = sum(
    1 for t in tickets.values() if t["status"] == "Active"
)
used_count = sum(
    1 for t in tickets.values() if t["status"] == "Used"
)

c1, c2, c3 = st.columns(3)

c1.metric("ACTIVE TICKETS", active_count)
c2.metric("USED TICKETS", used_count)
c3.metric("TRANSFER FEE", money(TRANSFER_FEE))

st.write("")


# =========================
# MAIN NAVIGATION
# =========================
verify_tab, transfer_tab, gate_tab, safety_tab = st.tabs([
    "01 · Verify Ticket",
    "02 · Transfer Ticket",
    "03 · Gate Check-in",
    "04 · Safety Center"
])


# =========================
# 01. VERIFY TICKET
# =========================
with verify_tab:

    st.subheader("Verify Your Ticket")
    st.caption(
        "Check whether your ticket code is valid before purchasing "
        "or entering the event."
    )

    with st.form("verify_form"):
        verify_code = st.text_input(
            "Ticket verification code",
            placeholder="e.g. CT-1001"
        ).strip().upper()

        verify_submit = st.form_submit_button(
            "VERIFY TICKET",
            use_container_width=True
        )

    if verify_submit:

        ticket = tickets.get(verify_code)
        error = status_message(ticket)

        if error:
            st.error(error)

        else:
            st.success("VERIFIED — This ticket is currently valid.")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("**Ticket Category**")
                st.write(ticket["tier"])

                st.markdown("**Face Value**")
                st.write(money(ticket["face_value"]))

            with col2:
                st.markdown("**Ticket Status**")
                st.write("Active")

                st.markdown("**ID Binding**")
                st.write(
                    "Enabled" if ticket["id_binding"] else "Not required"
                )


# =========================
# 02. SECURE TRANSFER
# =========================
with transfer_tab:

    st.subheader("Official Ticket Transfer")

    st.caption(
        "Transfer your ticket safely at face value or below. "
        "The original ticket is voided and a new code is issued."
    )

    with st.form("transfer_form"):

        old_code = st.text_input(
            "Original ticket code",
            placeholder="e.g. CT-1001"
        ).strip().upper()

        recipient = st.text_input(
            "New ticket holder's full name",
            placeholder="Enter recipient's name"
        ).strip()

        ticket = tickets.get(old_code)

        max_price = (
            ticket["face_value"]
            if ticket and ticket["status"] == "Active"
            else 10000000
        )

        resale_price = st.number_input(
            "Transfer price (VND)",
            min_value=0,
            max_value=max_price,
            value=0,
            step=100000
        )

        bind_id = st.checkbox(
            "Enable name matching at the gate (ID-binding)"
        )

        st.info(
            f"Transfer fee: {money(TRANSFER_FEE)}. "
            "The transfer price cannot exceed the original face value."
        )

        transfer_submit = st.form_submit_button(
            "CONFIRM TRANSFER",
            use_container_width=True
        )

    if transfer_submit:

        ticket = tickets.get(old_code)
        error = status_message(ticket)

        if error:
            st.error(error)

        elif not recipient:
            st.warning("Please enter the recipient's name.")

        elif resale_price <= 0:
            st.warning("Transfer price must be greater than zero.")

        elif resale_price > ticket["face_value"]:
            st.error("Resale price exceeds the original face value.")

        else:
            new_code = "CT-" + secrets.token_hex(4).upper()

            tickets[new_code] = {
                "tier": ticket["tier"],
                "face_value": ticket["face_value"],
                "holder": recipient if bind_id else "",
                "status": "Active",
                "id_binding": bind_id
            }

            ticket["status"] = "Voided"

            st.session_state.last_transfer = {
                "code": new_code,
                "price": resale_price,
                "fee": TRANSFER_FEE
            }

    if "last_transfer" in st.session_state:

        result = st.session_state.last_transfer

        st.success("TRANSFER COMPLETED SUCCESSFULLY!")

        st.markdown("**Your new ticket code:**")

        st.markdown(
            f'<div class="ticket-code">{result["code"]}</div>',
            unsafe_allow_html=True
        )

        st.write("")
        st.write(f"Transfer price: {money(result['price'])}")
        st.write(f"Service fee: {money(result['fee'])}")
        st.write(
            f"Total payment: {money(result['price'] + result['fee'])}"
        )

        st.caption(
            "The original ticket code has been voided. "
            "Only the newly issued code remains valid."
        )


# =========================
# 03. GATE CHECK-IN
# =========================
with gate_tab:

    st.subheader("Event Gate Check-in")

    st.caption(
        "Validate ticket codes and prevent duplicate entry. "
        "Name matching applies to ID-bound tickets."
    )

    with st.form("gate_form"):

        gate_code = st.text_input(
            "Scan or enter ticket code",
            placeholder="e.g. CT-1001"
        ).strip().upper()

        gate_name = st.text_input(
            "Ticket holder's full name",
            placeholder="Enter name if required"
        ).strip()

        gate_submit = st.form_submit_button(
            "VALIDATE & CHECK IN",
            use_container_width=True
        )

    if gate_submit:

        ticket = tickets.get(gate_code)
        error = status_message(ticket)

        if error:
            st.error(error)

        elif ticket["id_binding"] and (
            gate_name.casefold() != ticket["holder"].casefold()
        ):
            st.error(
                "IDENTITY MISMATCH. The name does not match this ticket."
            )

        else:
            ticket["status"] = "Used"

            st.success("ENTRY APPROVED!")

            st.markdown(
                '<div class="ticket-code">CHECK-IN SUCCESSFUL</div>',
                unsafe_allow_html=True
            )

            st.write("Ticket: " + gate_code)
            st.write("Category: " + ticket["tier"])
            st.write("Entry status: Used")

            st.caption(
                "This ticket code cannot be used again."
            )


# =========================
# 04. SAFETY CENTER
# =========================
with safety_tab:

    st.subheader("Ticket Safety Center")

    st.markdown("""
    <div class="section-card">
        <h3>Protect Yourself from Ticket Scams</h3>
        <p>Before buying or accepting a transferred ticket:</p>
        <p>✓ Verify the ticket through the official verification page.</p>
        <p>✓ Use the official transfer channel.</p>
        <p>✓ Never rely on screenshots as proof of ownership.</p>
        <p>✓ Check the ticket holder's identity when required.</p>
        <p>✓ Do not purchase tickets from suspicious websites.</p>
    </div>

    <div class="section-card">
        <h3>How CTicket Safe Works</h3>
        <p><b>Stage A — Verification</b><br>
        Public verification and single-use QR validation.</p>
        <p><b>Stage B — Secure Transfer</b><br>
        Face-value resale, old code cancellation and new code issuance.</p>
        <p><b>Stage C — ID Binding</b><br>
        Optional identity matching for high-demand ticket categories.</p>
    </div>
    """, unsafe_allow_html=True)

    st.warning(
        "Always verify your ticket before making a payment."
    )


# =========================
# DEMO INFORMATION
# =========================
with st.expander("View demonstration ticket codes"):

    st.markdown("""
    | Ticket Code | Category | Initial Status |
    |---|---|---|
    | CT-1001 | CAT 1 | Active |
    | CT-1002 | CAT 2 | Already Used |
    | CT-1003 | CAT 1 | Active · ID-bound |

    **Demo identity for CT-1003:** Alex Nguyen
    """)

    st.caption(
        "Use fictional data for this classroom demonstration."
    )


# =========================
# FOOTER
# =========================
st.markdown("""
<div class="footer">
    CTICKET SAFE · GROUP 10 · K26 - CC04<br>
    A CONCERT TICKET SECURITY PROTOTYPE
</div>
""", unsafe_allow_html=True)
