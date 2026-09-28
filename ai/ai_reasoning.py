import os
from groq import Groq

# Initialize the Groq client. It will automatically use the GROQ_API_KEY environment variable.
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_reasoning(seller_data: dict, pathways: list) -> str:
    if not pathways:
        return "No suitable recycling pathways found for this waste type."
    
    waste_type = seller_data.get('waste_type', 'waste')
    prompt = f"A user is trying to recycle '{waste_type}'.\n"
    prompt += f"Seller Details:\n"
    prompt += f"- Quantity: {seller_data.get('quantity')} {seller_data.get('unit')}\n"
    prompt += f"- Moisture: {seller_data.get('moisture')}%\n"
    prompt += f"- Contaminants: {seller_data.get('contaminants')}\n"
    prompt += f"- Location: {seller_data.get('district')}, {seller_data.get('state')}\n\n"
    prompt += "Here are some possible recycling pathways found in our knowledge base:\n"
    for i, p in enumerate(pathways, 1):
        prompt += f"{i}. {p['recovered_resource']} (Process: {p['required_process']}, Estimated Value: {p['est_value_per_ton']})\n"
    prompt += "\nPlease provide a brief, helpful reasoning on why these are good options considering the specific seller details (like contamination, moisture, quantity), what they mean, and what the user should consider."

    try:
        response = client.chat.completions.create(
        messages=[
            {"role": "system", "content": (
                "You are a waste management expert. Output ONLY a ranked list of pathways, "
                "best option first, one per line, in EXACTLY this format:\n"
                "Feasibility: X%\n"
                "WasteType -> Process -> RecoveredResource (Value: X/ton)\n"
                "No bullet points, no bold text, no extra commentary. "
                "The Feasibility line MUST be the very first line, where X is 0-100 based on how recyclable this waste is. "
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
