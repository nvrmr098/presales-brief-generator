import streamlit as st
from datetime import datetime

st.set_page_config(page_title="IPOINT Presales Copilot", page_icon="🧠", layout="wide")

st.title("🧠 IPOINT Presales Copilot")
st.caption("AI-assisted presales workspace for compliance, sustainability, BOM, and demo preparation.")

if "generated" not in st.session_state:
    st.session_state.generated = False
if "result" not in st.session_state:
    st.session_state.result = {}

sample_cases = {
    "Automotive supplier": {
        "industry": "Automotive",
        "product": "IPOINT Product Compliance + Product Sustainability",
        "demo_goal": "Show how one digital product twin can support compliance checks, supplier collaboration, BOM analysis, and Product Carbon Footprint insights in one workflow",
        "constraints": "Must mention REACH, RoHS, supplier collaboration, BOM import, Product Carbon Footprint, and scalable reporting for OEM customers",
        "customer_input": "A Tier-1 automotive supplier wants one system to manage material compliance and sustainability data across a complex BOM. They need to collect supplier declarations, identify REACH and RoHS risks, track recycled content, and calculate Product Carbon Footprints for selected components. Today, their teams work in separate tools, which slows customer reporting and makes it hard to explain trade-offs between compliance and sustainability."
    },
    "Electronics manufacturer": {
        "industry": "Electronics",
        "product": "IPOINT Compliance + Sustainability Intelligence",
        "demo_goal": "Show how compliance and sustainability data can be managed together across components and suppliers",
        "constraints": "Must mention supplier declarations, hazardous substance tracking, and customer reporting",
        "customer_input": "An electronics manufacturer wants to reduce compliance reporting effort and improve visibility into supplier-provided material data while also starting sustainability reporting for customers."
    }
}

with st.sidebar:
    st.header("Scenario")
    selected = st.selectbox("Load sample case", ["Custom"] + list(sample_cases.keys()))
    st.markdown("---")
    st.subheader("About")
    st.write("This prototype turns a customer case into a structured presales brief for solution consulting.")

if selected != "Custom":
    default_data = sample_cases[selected]
else:
    default_data = {
        "industry": "",
        "product": "",
        "demo_goal": "",
        "constraints": "",
        "customer_input": ""
    }

col1, col2 = st.columns(2)

with col1:
    industry = st.text_input("Industry", value=default_data["industry"])
    product = st.text_input("Product / Solution", value=default_data["product"])
    demo_goal = st.text_area("Demo Goal", value=default_data["demo_goal"], height=120)

with col2:
    constraints = st.text_area("Constraints / Must-Mentions", value=default_data["constraints"], height=120)
    customer_input = st.text_area("Customer Scenario / RfX / Notes", value=default_data["customer_input"], height=180)

def build_output(industry, product, demo_goal, constraints, customer_input):
    executive_summary = (
        f"This customer in the {industry} sector is looking for a more connected way to manage "
        f"compliance and sustainability information. The opportunity is to position {product} as a "
        f"single presales narrative around product data, supplier collaboration, and decision support."
    )

    business_needs = [
        "Create one source of truth for compliance and sustainability data.",
        "Reduce manual effort in collecting and validating supplier information.",
        "Improve visibility across BOM-level risk and reporting needs.",
        "Support customer-facing reporting with a faster and more credible workflow."
    ]

    compliance_risks = [
        "Missing or inconsistent supplier declarations may block accurate compliance assessments.",
        "REACH or RoHS-related material issues may surface late if BOM data is fragmented.",
        "Auditability becomes difficult when data sits across separate tools and teams."
    ]

    sustainability_risks = [
        "Product Carbon Footprint calculations may be incomplete without structured supplier data.",
        "Recycled content and environmental claims may be hard to validate consistently.",
        "Teams may struggle to explain trade-offs between sustainability goals and compliance obligations."
    ]

    demo_storyline = [
        "Start with the customer problem: fragmented data, slow reporting, and unclear ownership.",
        "Show BOM or product structure ingestion and how data is organized centrally.",
        "Demonstrate supplier collaboration and declaration collection workflow.",
        "Highlight compliance checks for restricted substances and reporting needs.",
        "Show sustainability insight such as Product Carbon Footprint or recycled content visibility.",
        "End with executive reporting and a value-based summary for customer stakeholders."
    ]

    questions = [
        "Which regulatory frameworks are most urgent for you right now?",
        "How are you currently collecting supplier declarations and BOM data?",
        "Where do compliance and sustainability teams work separately today?",
        "Which customer or OEM reporting deadlines create the most pressure?",
        "What would success look like after the first 90 days of implementation?"
    ]

    objections = [
        ("This seems complex to implement.", "Start with one product line or reporting use case and expand gradually."),
        ("Our supplier data quality is too inconsistent.", "Use the workflow to expose gaps early and structure supplier collaboration."),
        ("We already have several systems.", "Position the solution as a unifying layer for product intelligence rather than a rip-and-replace story.")
    ]

    wow_moment = (
        "A strong wow moment is showing how one product view can connect BOM structure, supplier input, "
        "compliance checks, and sustainability insight in one presales storyline."
    )

    follow_up_email = f"""Subject: Follow-up on {product} discussion

Dear [Customer Name],

Thank you for the discussion today. Based on your goals, I see a strong opportunity to use {product} to connect compliance and sustainability data in one workflow for the {industry} context.

In a follow-up session, I would focus on how the solution supports {demo_goal.lower()} while addressing priorities such as {constraints.lower()}.

Best regards,
[Your Name]
"""

    return {
        "executive_summary": executive_summary,
        "business_needs": business_needs,
        "compliance_risks": compliance_risks,
        "sustainability_risks": sustainability_risks,
        "demo_storyline": demo_storyline,
        "questions": questions,
        "objections": objections,
        "wow_moment": wow_moment,
        "follow_up_email": follow_up_email,
    }

if st.button("Generate Presales Brief", type="primary"):
    if not industry or not product or not customer_input:
        st.error("Please fill at least Industry, Product, and Customer Scenario.")
    else:
        st.session_state.result = build_output(industry, product, demo_goal, constraints, customer_input)
        st.session_state.generated = True

if st.session_state.generated:
    result = st.session_state.result
    tab1, tab2, tab3, tab4 = st.tabs(["Summary", "Risks", "Demo Plan", "Customer Output"])

    with tab1:
        st.subheader("Executive Summary")
        st.write(result["executive_summary"])
        st.subheader("Business Needs")
        for item in result["business_needs"]:
            st.markdown(f"- {item}")

    with tab2:
        st.subheader("Compliance Risks")
        for item in result["compliance_risks"]:
            st.markdown(f"- {item}")
        st.subheader("Sustainability Risks")
        for item in result["sustainability_risks"]:
            st.markdown(f"- {item}")

    with tab3:
        st.subheader("Demo Storyline")
        for i, item in enumerate(result["demo_storyline"], start=1):
            st.markdown(f"{i}. {item}")
        st.subheader("Discovery Questions")
        for item in result["questions"]:
            st.markdown(f"- {item}")
        st.subheader("Wow Moment")
        st.info(result["wow_moment"])

    with tab4:
        st.subheader("Objections and Responses")
        for objection, response in result["objections"]:
            st.markdown(f"**Objection:** {objection}")
            st.markdown(f"**Response:** {response}")
            st.markdown("---")
        st.subheader("Follow-up Email")
        st.code(result["follow_up_email"], language="text")

    output_text = f"""
IPOINT PRESALES COPILOT
Generated: {datetime.now().strftime("%Y-%m-%d %H:%M")}

Executive Summary
{result["executive_summary"]}

Business Needs
- """ + "\n- ".join(result["business_needs"]) + """

Compliance Risks
- """ + "\n- ".join(result["compliance_risks"]) + """

Sustainability Risks
- """ + "\n- ".join(result["sustainability_risks"]) + """

Demo Storyline
1. """ + "\n2. ".join(result["demo_storyline"][1:]) if len(result["demo_storyline"]) > 1 else ""

    output_text = f"""IPOINT PRESALES COPILOT
Generated: {datetime.now().strftime("%Y-%m-%d %H:%M")}

Executive Summary
{result["executive_summary"]}

Business Needs
- {'\n- '.join(result["business_needs"])}

Compliance Risks
- {'\n- '.join(result["compliance_risks"])}

Sustainability Risks
- {'\n- '.join(result["sustainability_risks"])}

Demo Storyline
1. {result["demo_storyline"][0]}
2. {result["demo_storyline"][1]}
3. {result["demo_storyline"][2]}
4. {result["demo_storyline"][3]}
5. {result["demo_storyline"][4]}
6. {result["demo_storyline"][5]}

Discovery Questions
- {'\n- '.join(result["questions"])}

Wow Moment
{result["wow_moment"]}

Follow-up Email
{result["follow_up_email"]}
"""
    st.download_button(
        "Download Brief",
        data=output_text,
        file_name="ipoint_presales_brief.txt",
        mime="text/plain"
    )