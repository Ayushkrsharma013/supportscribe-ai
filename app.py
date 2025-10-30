import streamlit as st
from openai import OpenAI
import os
import json
from dotenv import load_dotenv
import time

# Load environment variables
load_dotenv()

# Configure OpenAI client with new API
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

st.set_page_config(page_title="SupportScribe AI", page_icon="✉️", layout="wide")

# Custom CSS for better styling
st.markdown("""
<style>
            /* ====== GLOBAL PAGE STYLING ====== */
body, .stApp {
    background-color: #0e1117 !important;
    color: #ffffff !important;
    font-family: 'Inter', sans-serif !important;
}

.main-header {
    font-size: 2.8rem !important;
    color: #ffffff;
    text-align: center;
    margin-bottom: 1rem;
    font-weight: 700;
    letter-spacing: 0.5px;
}
.sub-header {
    font-size: 1.1rem !important;
    color: #b0b0b0;
    text-align: center;
    margin-bottom: 2rem;
}

/* ====== UNIFORM METRIC CARD STYLING ====== */
.metric-card {
    background: #1a1d23;
    padding: 1.5rem;
    border-radius: 16px;
    text-align: center;
    color: #fff;
    box-shadow: 0 4px 12px rgba(0,0,0,0.3);
    transition: all 0.3s ease;
    border: 1px solid rgba(255,255,255,0.05);
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    height: 200px;              /* Equal height for all cards */
    width: 100%;                /* Equal width across columns */
    min-width: 220px;
    box-sizing: border-box;
}
.metric-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 6px 18px rgba(0,0,0,0.4);
}

/* ====== TEXT INSIDE CARDS ====== */
.metric-card h3 {
    font-size: 1.1rem;
    color: #cfcfcf;
    margin-bottom: 0.6rem;
    font-weight: 500;
}
.metric-card h2 {
    font-size: 1.6rem;
    font-weight: 700;
    color: #ffffff;
    margin: 0.3rem 0;
}
.metric-card p {
    color: #9aa0a6;
    font-size: 0.9rem;
    margin-top: 0.4rem;
}

/* ====== PRIORITY TAG STYLES ====== */
.priority-critical {
    background-color: #ff4b4b;
    color: #fff;
    padding: 0.5rem 1rem;
    border-radius: 6px;
    font-weight: 700;
    font-size: 1rem;
    min-width: 100px;
}
.priority-high {
    background-color: #ffa64b;
    color: #fff;
    padding: 0.5rem 1rem;
    border-radius: 6px;
    font-weight: 700;
    font-size: 1rem;
    min-width: 100px;
}
.priority-medium {
    background-color: #ffd64b;
    color: #111;
    padding: 0.5rem 1rem;
    border-radius: 6px;
    font-weight: 700;
    font-size: 1rem;
    min-width: 100px;
}
.priority-low {
    background-color: #4bff4b;
    color: #111;
    padding: 0.5rem 1rem;
    border-radius: 6px;
    font-weight: 700;
    font-size: 1rem;
    min-width: 100px;
}

/* ====== SENTIMENT COLORS ====== */
.sentiment-positive {
    color: #00e676;
    font-weight: 700;
    font-size: 1.2rem;
}
.sentiment-neutral {
    color: #ffb300;
    font-weight: 700;
    font-size: 1.2rem;
}
.sentiment-negative {
    color: #ff1744;
    font-weight: 700;
    font-size: 1.2rem;
}

/* ====== BUTTON DESIGN ====== */
div.stButton > button {
    background: linear-gradient(135deg, #1f77b4, #2ca8ff);
    color: white;
    border: none;
    border-radius: 8px;
    padding: 0.6rem 1rem;
    font-weight: 600;
    transition: all 0.3s ease;
}
div.stButton > button:hover {
    background: linear-gradient(135deg, #2ca8ff, #1f77b4);
    transform: scale(1.03);
}

/* ====== GET STARTED SECTION ====== */
.get-started-box {
    background: #1a1d23;
    color: #ffffff;
    text-align: center;
    padding: 2.5rem 2rem;
    border-radius: 16px;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.4);
    border: 1px solid rgba(255, 255, 255, 0.05);
    margin: 2.5rem auto;
    max-width: 700px;
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}
.get-started-box:hover {
    transform: translateY(-4px);
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.5);
}
.get-started-box h3 {
    font-size: 1.9rem;
    font-weight: 700;
    color: #ffffff;
    margin-bottom: 1rem;
}
.get-started-box p {
    font-size: 1.05rem;
    color: #b0b0b0;
    line-height: 1.6;
    margin-bottom: 0.5rem;
}
.get-started-box span {
    display: block;
    margin-top: 0.4rem;
}

/* ====== FEATURES SECTION ====== */
[data-testid="column"] > div {
    background: #1a1d23;
    border-radius: 12px;
    padding: 1rem 1.2rem;
    border: 1px solid rgba(255, 255, 255, 0.05);
    box-shadow: 0 3px 10px rgba(0, 0, 0, 0.2);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}
[data-testid="column"] > div:hover {
    transform: translateY(-4px);
    box-shadow: 0 5px 18px rgba(0, 0, 0, 0.3);
}

/* ====== FOOTER ====== */
footer, .stFooter {
    text-align: center;
    color: #666 !important;
    font-size: 0.9rem !important;
    margin-top: 2rem;
}

/* ====== MOBILE RESPONSIVENESS ====== */
@media (max-width: 768px) {
    .metric-card {
        height: 170px;
        padding: 1rem;
        min-width: unset;
    }
    .get-started-box {
        padding: 1.5rem 1rem;
        max-width: 95%;
    }
    .get-started-box h3 {
        font-size: 1.6rem;
    }
    .get-started-box p {
        font-size: 0.95rem;
    }
}

</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">🤖 SupportScribe AI</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Automate your support ticket triage and response drafting with AI-powered insights</p>', unsafe_allow_html=True)

# Create columns for layout
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 📝 Enter Support Ticket")
    # Text area for user input
    ticket_text = st.text_area(
        "Paste the customer support ticket below:",
        height=250,
        placeholder="e.g., Hi, I'm really frustrated. I tried to upgrade my plan but my payment failed and now my account is locked. I need this fixed ASAP!",
        label_visibility="collapsed"
    )

with col2:
    st.markdown("### 💡 Example Tickets")
    examples = st.selectbox(
        "Try these examples:",
        [
            "Select an example...",
            "🚨 Payment Issue - 'I was charged twice! Need refund ASAP!'",
            "🔧 Technical Problem - 'Cannot login, getting error 500'", 
            "💡 Feature Request - 'Please add dark mode to mobile app'",
            "👍 Positive Feedback - 'Love the new update! Great work!'",
            "🔐 Account Help - 'Forgot password, reset link not working'"
        ]
    )
    
    if examples != "Select an example...":
        example_texts = {
            "🚨 Payment Issue - 'I was charged twice! Need refund ASAP!'": "URGENT! My payment was charged twice this month! Transaction IDs #12345 and #12346. I need an immediate refund or I'm filing a chargeback. This is unacceptable!",
            "🔧 Technical Problem - 'Cannot login, getting error 500'": "I can't log into my account. I keep getting 'Server Error 500' when trying to access the dashboard. I've tried resetting my password but the email never arrives. Need help ASAP for my important project.",
            "💡 Feature Request - 'Please add dark mode to mobile app'": "Love your product! It would be amazing if you could add dark mode to the mobile app. The current white background is hard on the eyes at night. Keep up the great work!",
            "👍 Positive Feedback - 'Love the new update! Great work!'": "The new update is fantastic! The interface is much cleaner and I love the new analytics features. Thank you for listening to user feedback!",
            "🔐 Account Help - 'Forgot password, reset link not working'": "I forgot my password and the reset link isn't working. Can you help me regain access to my account? My username is john_doe."
        }
        ticket_text = example_texts.get(examples, ticket_text)

# Analyze button
if st.button("🚀 Analyze Ticket", type="primary", use_container_width=True) and ticket_text:
    
    # Create a custom analyzing animation
    with st.spinner(""):
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        # Simulate analysis steps with progress
        steps = [
            "📥 Reading ticket content...",
            "🔍 Analyzing sentiment and urgency...", 
            "🏷️ Categorizing issue type...",
            "✍️ Drafting response...",
            "✅ Finalizing analysis..."
        ]
        
        for i, step in enumerate(steps):
            progress_bar.progress((i + 1) * 20)
            status_text.markdown(f"<div style='text-align: center; font-size: 1.2rem;'>{step}</div>", unsafe_allow_html=True)
            time.sleep(0.5)  # Simulate processing time
        
        progress_bar.empty()
        status_text.empty()

    # Actual API call
    with st.spinner("🤖 Consulting AI assistant..."):
        try:
            # Construct the prompt for the LLM
            prompt = f"""
            You are an AI assistant for a customer support team. Analyze the following support ticket and return a JSON object with the following keys:
            - "category": one of ['Billing', 'Technical Issue', 'Account Access', 'Feature Request', 'General Feedback', 'Other']
            - "priority": one of ['Low', 'Medium', 'High', 'Critical'] (based on urgency and customer sentiment)
            - "sentiment": one of ['Positive', 'Neutral', 'Negative']
            - "summary": a one-sentence summary of the ticket.
            - "response_draft": a polite, empathetic, and helpful first-response draft addressing the customer's issue.

            Ticket Content:
            {ticket_text}

            JSON Response:
            """

            # Call the OpenAI API with new syntax
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1,
                max_tokens=500
            )

            # Parse the LLM's response with new syntax
            llm_output = response.choices[0].message.content.strip()
            # Sometimes the response might be wrapped in code blocks. This handles it.
            if llm_output.startswith("```json"):
                llm_output = llm_output[7:]
            if llm_output.endswith("```"):
                llm_output = llm_output[:-3]
            
            data = json.loads(llm_output)

            # Display the results with enhanced UI
            st.success("🎉 Analysis Complete!")
            
            # Metrics in cards
            st.markdown("### 📊 Ticket Analysis Results")
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                # Category with icons
                category_icons = {
                    'Billing': '💳',
                    'Technical Issue': '🔧', 
                    'Account Access': '🔐',
                    'Feature Request': '💡',
                    'General Feedback': '📝',
                    'Other': '❓'
                }
                icon = category_icons.get(data['category'], '📋')
                st.markdown(f'<div class="metric-card"><h3>{icon} Category</h3><h2>{data["category"]}</h2></div>', unsafe_allow_html=True)
            
            with col2:
                # Priority with color coding
                priority_icons = {
                    'Critical': '🔴',
                    'High': '🟠', 
                    'Medium': '🟡',
                    'Low': '🟢'
                }
                icon = priority_icons.get(data['priority'], '⚪')
                priority_class = f"priority-{data['priority'].lower()}"
                st.markdown(f'<div class="metric-card"><h3>{icon} Priority</h3><div class="{priority_class}">{data["priority"]}</div></div>', unsafe_allow_html=True)
            
            with col3:
                # Sentiment with emojis
                sentiment_emojis = {
                    'Positive': '😊',
                    'Neutral': '😐', 
                    'Negative': '😠'
                }
                icon = sentiment_emojis.get(data['sentiment'], '🤔')
                sentiment_class = f"sentiment-{data['sentiment'].lower()}"
                st.markdown(f'<div class="metric-card"><h3>{icon} Sentiment</h3><div class="{sentiment_class}">{data["sentiment"]}</div></div>', unsafe_allow_html=True)
            
            with col4:
                # Response time saved
                st.markdown(f'<div class="metric-card"><h3>⏱️ Time Saved</h3><h2>~4-5 min</h2><p>Estimated manual processing time</p></div>', unsafe_allow_html=True)

            # Ticket Summary
            st.markdown("### 📋 Ticket Summary")
            st.info(f"📝 {data['summary']}")

            # Response Draft
            st.markdown("### 💌 Suggested Response Draft")
            st.markdown("**Edit the draft below and copy it for use:**")
            
            # Enhanced text area with copy functionality hint
            response_draft = st.text_area(
                "Response Draft:",
                value=data['response_draft'],
                height=200,
                key="draft"
            )
            
            # Quick actions
            st.markdown("### ⚡ Quick Actions")
            col1, col2, col3 = st.columns(3)
            with col1:
                if st.button("📋 Copy to Clipboard", use_container_width=True):
                    st.code(response_draft, language=None)
                    st.success("Response copied to clipboard! (Manually select and copy)")
            with col2:
                if st.button("🔄 Regenerate Draft", use_container_width=True):
                    st.rerun()
            with col3:
                if st.button("🧹 Clear All", use_container_width=True):
                    st.rerun()

        except json.JSONDecodeError:
            st.error("❌ Failed to parse the AI's response. Please try again.")
        except Exception as e:
            st.error(f"❌ An error occurred: {e}")

else:
    if not ticket_text:
        # Show welcome state
        st.markdown("---")
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown("""
            <div style='text-align: center; padding: 2rem; background-color: #f0f2f6; border-radius: 10px;'>
                <h3>🚀 Get Started</h3>
                <p>Paste a support ticket above or select an example to see SupportScribe in action!</p>
                <p>✨ Watch as we automatically analyze and draft responses</p>
            </div>
            """, unsafe_allow_html=True)
            
        # Features overview
        st.markdown("### 💫 What SupportScribe Does")
        features_col1, features_col2, features_col3 = st.columns(3)
        
        with features_col1:
            st.markdown("""
            **🔍 Smart Analysis**
            - Automatic categorization
            - Sentiment detection  
            - Priority assessment
            """)
            
        with features_col2:
            st.markdown("""
            **✍️ AI Drafting**
            - Context-aware responses
            - Professional tone
            - Empathetic language
            """)
            
        with features_col3:
            st.markdown("""
            **⏱️ Efficiency Boost**
            - Reduce processing time
            - Consistent quality
            - Agent empowerment
            """)

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #666;'>"
    "Built with ❤️ using Streamlit & OpenAI | SupportScribe AI - Revolutionizing Customer Support"
    "</div>", 
    unsafe_allow_html=True
)