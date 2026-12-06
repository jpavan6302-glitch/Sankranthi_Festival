from langchain_google_genai import ChatGoogleGenerativeAI
model = "gemini-3.5-flash-lite"
api_key ="AIzaSyA_P0FInYYp7dfFmjoaMizyt1vrVO0GDt0"
temperature = 0.1

llm= ChatGoogleGenerativeAI(
        model=model,
        google_api_key=api_key,
        temperature=temperature,
        max_retries=2,  # helps with occasional free-tier rate limits
    )

response = llm.invoke ("""# Project: South Indian Sankranthi Festival Sentiment Analysis Using LangChain and Gemini

**Objective:**

To develop an automated AI-based research system that analyzes cultural, business, and agricultural (harvesting) sentiment surrounding the upcoming Sankranthi/Pongal festival across five South Indian states: Andhra Pradesh, Telangana, Tamil Nadu, Kerala, and Karnataka.

The project focuses on identifying regional festival activities, business opportunities, consumer shopping trends, agricultural production, and harvesting conditions to understand the overall festival impact across South India.

**Methodology:**

1. Identified important cultural, commercial, and agricultural regions across the five South Indian states.
2. Identified relevant websites, regional news portals, government websites, agricultural portals, and business reports for collecting reliable information.
3. Used Google Gemini with Google Search grounding to research current festival-related cultural activities, consumer demand, retail trends, and agricultural market conditions.
4. Analyzed cultural celebrations, shopping behaviour, business opportunities, crop production, harvesting activities, and farmers' expectations.
5. Classified the collected information into positive, negative, neutral, mixed, or insufficient-data sentiment categories.
6. Consolidated state-wise findings using LangChain prompt templates and Gemini.
7. Used Pydantic structured output to validate the generated responses and maintain a consistent data structure.
8. Generated the final state-wise sentiment report in JSON format for further analysis and reporting.

**Major Focus Areas:**

1. **Cultural Sentiment:**
   - Regional traditions and festival celebrations.
   - Cultural events and public participation.
   - Local customs and festival activities.

2. **Business Sentiment:**
   - Festival shopping and consumer demand.
   - Retail, textile, grocery, and food businesses.
   - Regional business opportunities and market trends.

3. **Harvesting Sentiment:**
   - Major crops and agricultural regions.
   - Paddy harvesting and crop production.
   - Farmers' expectations and agricultural market prices.

**Technologies Used:**

- Python
- LangChain
- Google Gemini API
- Prompt Engineering
- Google Search Grounding
- Pydantic
- JSON
- Python-dotenv
- Logging and Exception Handling

**Expected Outcome:**

To generate an automated, evidence-based, state-wise JSON report highlighting Sankranthi/Pongal cultural celebrations, festival-related business opportunities, consumer demand, agricultural production, and harvesting conditions across Andhra Pradesh, Telangana, Tamil Nadu, Kerala, and Karnataka.

The final system should provide reliable regional insights, identify important business and agricultural opportunities, and summarize the overall cultural, business, and harvesting sentiment across South India.""")
print("Type of response :", type(response).__name__)  # AIMessage
print("Answer           :", response.content)
print("Token usage      :", response.usage_metadata)