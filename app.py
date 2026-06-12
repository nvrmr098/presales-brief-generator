import streamlit as st

st.set_page_config(page_title="Presales Brief Generator", page_icon="📋")

st.title("📋 Presales Brief Generator")
st.markdown("Generate structured presales briefs for solution consultants from customer scenarios.")

st.header("📝 Input: Customer Scenario")

industry = st.text_input("Customer Industry", placeholder="e.g., Automotive, Retail, Manufacturing")
problem = st.text_area(
    "Problem Statement or RfX Text",
    height=150,
    placeholder="Paste the customer's request or description of their problem..."
)
product = st.text_input("Product/Module Name", placeholder="e.g., Product Compliance, Sustainability Software")
demo_goal = st.text_input("Demo Goal", placeholder="What the customer wants to see in the demo")
constraints = st.text_input(
    "Constraints/Must-Mention Points",
    placeholder="e.g., pricing limits, GDPR compliance, SAP integration"
)

if st.button("🚀 Generate Presales Brief", type="primary"):
    if not industry or not problem or not product:
        st.error("Please fill in Industry, Problem Statement, and Product Name.")
    else:
        problem_words = problem.split()[:5] if problem.split() else ["requirements"]

        needs_summary = [
            f"Track and manage {problem_words[0]} across operations",
            f"Ensure compliance with industry regulations in {industry}",
            f"Implement {product} to solve core challenges",
            f"Address demo goal: {demo_goal if demo_goal else 'showcase key features'}"
        ]

        solution_angle = f"Position {product} as the solution that directly addresses {industry} compliance and operational needs, enabling the customer to {demo_goal if demo_goal else 'achieve their goals'} while meeting constraints like {constraints if constraints else 'standard requirements'}."

        demo_storyline = [
            "Step 1: Introduction - Show dashboard overview and key metrics",
            "Step 2: Problem Context - Walk through customer's specific scenario",
            "Step 3: Core Feature - Demonstrate main functionality addressing the problem",
            "Step 4: Integration - Show how it connects with existing systems",
            "Step 5: Compliance & Reporting - Highlight regulatory features",
            "Step 6: Next Steps - Summarize and propose follow-up"
        ]

        questions = [
            "What is your current timeline for implementing this solution?",
            "Who are the key stakeholders involved in this decision?",
            "What systems do you currently use that this needs to integrate with?",
            "What are your top 3 priorities: cost, speed, compliance, or features?",
            f"Are there specific {industry} regulations you must comply with?"
        ]

        risks = []
        if not constraints:
            risks.append("No constraints mentioned - need to clarify pricing or technical limits")
        if demo_goal == "":
            risks.append("Demo goal not specified - need to understand customer expectations")
        risks.append("Problem statement may need clarification on specific requirements")
        risks.append("Integration requirements with existing systems not fully defined")

        email = f"""Subject: Follow-up on {product} Discussion

Dear [Customer Name],

Thank you for the time today to discuss {product} and your needs in the {industry} sector. Based on our conversation, I believe our solution can help you {demo_goal if demo_goal else 'achieve your objectives'}.

I'll prepare a detailed proposal addressing the points we discussed, including {constraints if constraints else 'standard compliance requirements'}. Let me know if you'd like to schedule a follow-up to review it.

Best regards,
[Your Name]
[Company]"""

        st.header("🎯 Generated Presales Brief")

        st.markdown("### 1. CUSTOMER NEEDS SUMMARY")
        for need in needs_summary:
            st.write(f"• {need}")

        st.markdown("### 2. SOLUTION ANGLE")
        st.write(solution_angle)

        st.markdown("### 3. DEMO STORYLINE")
        for step in demo_storyline:
            st.write(step)

        st.markdown("### 4. QUESTIONS TO ASK NEXT")
        for q in questions:
            st.write(f"• {q}")

        st.markdown("### 5. RISKS OR MISSING INFO")
        for risk in risks:
            st.write(f"⚠️ {risk}")

        st.markdown("### 6. DRAFT FOLLOW-UP EMAIL")
        st.text(email)

st.markdown("---")
st.markdown("This brief is for human review before sending to customers.")