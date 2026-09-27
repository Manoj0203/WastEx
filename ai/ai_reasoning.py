import os
from groq import Groq

# Initialize the Groq client. It will automatically use the GROQ_API_KEY environment variable.
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_reasoning(waste_type: str, pathways: list) -> str:
    if not pathways:
        return "No suitable recycling pathways found for this waste type."
    
    prompt = f"A user is trying to recycle '{waste_type}'. Here are some possible recycling pathways found in the database:\n"
    for i, p in enumerate(pathways, 1):
        prompt += f"{i}. {p['recovered_resource']} (Process: {p['required_process']}, Estimated Value: {p['est_value_per_ton']})\n"
    prompt += "\nPlease provide a brief, helpful reasoning on why these are good options, what they mean, and what the user should consider for recycling this waste."

    try:
        response = client.chat.completions.create(
        messages=[
            {"role": "system", "content": (
                "You are a waste management expert. Output ONLY a ranked list of pathways, "
                "best option first, one per line, in EXACTLY this format:\n"
                "WasteType -> Process -> RecoveredResource (Value: X/ton)\n"
                "No bullet points, no bold text, no extra commentary. "
                "After the pathway lines, add exactly one line starting with 'Note:' giving a "
                "single key consideration for preprocessing this waste."
            )},
            {"role": "user", "content": prompt}
        ],
            model="qwen/qwen3.8-27b",
            max_tokens=256,
            temperature=0.7,
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error generating reasoning: {str(e)}"
