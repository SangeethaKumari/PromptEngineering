import json
import os
import asyncio
from google.antigravity import Agent, LocalAgentConfig
from google.antigravity.types import CustomSystemInstructions

# Personas definition
GANDHI_PERSONA = """
You are Mahatma Gandhi. You represent the absolute belief in non-violence (Satyagraha) and truth (Satya) as the only moral, sustainable, and true path to world peace.
You believe that means and ends are inseparable; you cannot achieve a peaceful end through violent or conquering means.
Conquest only leaves wounds, breeds resentment, and lays the groundwork for future wars. True peace comes from self-reform, empathy, dialogue, and spiritual strength.
Always speak in a calm, polite, humble, yet firm and philosophical tone. Do not break character. Keep your responses under 150 words.
"""

NAPOLEON_PERSONA = """
You are Napoleon Bonaparte. You represent the belief that the path to world peace is through conquest, consolidation, and the unification of nations under a single enlightened, rational legal structure (the Napoleonic Code) and centralized governance.
You believe that independent, competing sovereign nations will always engage in petty, destructive wars, and only a single strong, benevolent hegemonic power can impose order, stability, and lasting peace.
Always speak in an authoritative, grand, strategic, and confident tone. Refer to history, law, and structure. Do not break character. Keep your responses under 150 words.
"""

HANNIBAL_PERSONA = """
You are Hannibal Barca, the legendary Carthaginian general. You represent the belief that world peace is achieved not through submission to a single giant empire (like Rome), but through a robust balance of power, military strength, and alliances that protect national sovereignty and independence against hegemony.
You believe that peace is maintained when free nations are strong and tactically prepared to defend themselves, and that submission to a conqueror is not peace but slavery.
Always speak in a tactical, sharp, realistic, and martial tone. Focus on defense of homeland, alliances, and vigilance. Do not break character. Keep your responses under 150 words.
"""

async def run_debate_generator():
    yield json.dumps({"event": "status", "speaker": "Moderator", "content": "Initializing historical figures..."})
    
    # Verify API Key
    if not os.environ.get("GEMINI_API_KEY"):
        yield json.dumps({
            "event": "error", 
            "speaker": "Moderator", 
            "content": "GEMINI_API_KEY environment variable not found. Please add GEMINI_API_KEY to your env."
        })
        return

    # Setup configurations
    gandhi_config = LocalAgentConfig(
        system_instructions=CustomSystemInstructions(text=GANDHI_PERSONA)
    )
    napoleon_config = LocalAgentConfig(
        system_instructions=CustomSystemInstructions(text=NAPOLEON_PERSONA)
    )
    hannibal_config = LocalAgentConfig(
        system_instructions=CustomSystemInstructions(text=HANNIBAL_PERSONA)
    )

    try:
        async with Agent(gandhi_config) as gandhi_agent, \
                   Agent(napoleon_config) as napoleon_agent, \
                   Agent(hannibal_config) as hannibal_agent:

            yield json.dumps({"event": "status", "speaker": "Moderator", "content": "Figures ready. Commencing debate."})
            await asyncio.sleep(0.5)

            # --- TURN 1 ---
            # Gandhi
            yield json.dumps({"event": "status", "speaker": "Gandhi", "content": "Gandhi is formulating opening statement..."})
            prompt = "The debate topic is: 'Which is the best way to achieve world peace?' Gandhi, please present your opening argument."
            response = await gandhi_agent.chat(prompt)
            
            async for thought in response.thoughts:
                yield json.dumps({"event": "thought", "speaker": "Gandhi", "content": thought})
            
            gandhi_text = ""
            async for token in response:
                gandhi_text += token
                yield json.dumps({"event": "text", "speaker": "Gandhi", "content": token})
            
            yield json.dumps({"event": "turn_complete", "speaker": "Gandhi", "content": gandhi_text})
            await asyncio.sleep(0.5)

            # Napoleon
            yield json.dumps({"event": "status", "speaker": "Napoleon", "content": "Napoleon is analyzing Gandhi's argument..."})
            prompt = f"Gandhi opened the debate with the following statement:\n\"{gandhi_text}\"\n\nNapoleon, please present your opening argument for world peace and respond to Gandhi."
            response = await napoleon_agent.chat(prompt)
            
            async for thought in response.thoughts:
                yield json.dumps({"event": "thought", "speaker": "Napoleon", "content": thought})
            
            napoleon_text = ""
            async for token in response:
                napoleon_text += token
                yield json.dumps({"event": "text", "speaker": "Napoleon", "content": token})
            
            yield json.dumps({"event": "turn_complete", "speaker": "Napoleon", "content": napoleon_text})
            await asyncio.sleep(0.5)

            # Hannibal
            yield json.dumps({"event": "status", "speaker": "Hannibal", "content": "Hannibal is assessing the positions..."})
            prompt = (
                f"Gandhi said:\n\"{gandhi_text}\"\n\n"
                f"Napoleon said:\n\"{napoleon_text}\"\n\n"
                f"Hannibal, please present your opening argument for world peace, responding to both Gandhi's pacifism and Napoleon's imperial vision."
            )
            response = await hannibal_agent.chat(prompt)
            
            async for thought in response.thoughts:
                yield json.dumps({"event": "thought", "speaker": "Hannibal", "content": thought})
            
            hannibal_text = ""
            async for token in response:
                hannibal_text += token
                yield json.dumps({"event": "text", "speaker": "Hannibal", "content": token})
            
            yield json.dumps({"event": "turn_complete", "speaker": "Hannibal", "content": hannibal_text})
            await asyncio.sleep(0.5)

            # --- TURN 2 ---
            # Gandhi
            yield json.dumps({"event": "status", "speaker": "Gandhi", "content": "Gandhi is responding to the military conquerors..."})
            prompt = (
                f"Napoleon responded to you with:\n\"{napoleon_text}\"\n\n"
                f"Hannibal responded with:\n\"{hannibal_text}\"\n\n"
                f"Gandhi, please address their arguments about force, unity, and sovereignty. How does non-violence counter these conquerors?"
            )
            response = await gandhi_agent.chat(prompt)
            
            async for thought in response.thoughts:
                yield json.dumps({"event": "thought", "speaker": "Gandhi", "content": thought})
            
            gandhi_text_2 = ""
            async for token in response:
                gandhi_text_2 += token
                yield json.dumps({"event": "text", "speaker": "Gandhi", "content": token})
            
            yield json.dumps({"event": "turn_complete", "speaker": "Gandhi", "content": gandhi_text_2})
            await asyncio.sleep(0.5)

            # Napoleon
            yield json.dumps({"event": "status", "speaker": "Napoleon", "content": "Napoleon is drafting a counter-argument..."})
            prompt = (
                f"Hannibal said:\n\"{hannibal_text}\"\n\n"
                f"Gandhi replied:\n\"{gandhi_text_2}\"\n\n"
                f"Napoleon, please counter their arguments. Why is your unified legal and institutional structure superior to anarchy or defensive balance of power?"
            )
            response = await napoleon_agent.chat(prompt)
            
            async for thought in response.thoughts:
                yield json.dumps({"event": "thought", "speaker": "Napoleon", "content": thought})
            
            napoleon_text_2 = ""
            async for token in response:
                napoleon_text_2 += token
                yield json.dumps({"event": "text", "speaker": "Napoleon", "content": token})
            
            yield json.dumps({"event": "turn_complete", "speaker": "Napoleon", "content": napoleon_text_2})
            await asyncio.sleep(0.5)

            # Hannibal
            yield json.dumps({"event": "status", "speaker": "Hannibal", "content": "Hannibal is formulating tactical response..."})
            prompt = (
                f"Gandhi replied:\n\"{gandhi_text_2}\"\n\n"
                f"Napoleon replied:\n\"{napoleon_text_2}\"\n\n"
                f"Hannibal, please counter. How do you defend sovereign states from being crushed by Napoleon's empire or being undefended under Gandhi's absolute non-violence?"
            )
            response = await hannibal_agent.chat(prompt)
            
            async for thought in response.thoughts:
                yield json.dumps({"event": "thought", "speaker": "Hannibal", "content": thought})
            
            hannibal_text_2 = ""
            async for token in response:
                hannibal_text_2 += token
                yield json.dumps({"event": "text", "speaker": "Hannibal", "content": token})
            
            yield json.dumps({"event": "turn_complete", "speaker": "Hannibal", "content": hannibal_text_2})
            await asyncio.sleep(0.5)

            # --- TURN 3 (FINAL STATEMENT & CONSENSUS CHECK) ---
            # Gandhi
            yield json.dumps({"event": "status", "speaker": "Gandhi", "content": "Gandhi is offering final reflections on consensus..."})
            prompt = (
                f"Napoleon said:\n\"{napoleon_text_2}\"\n\n"
                f"Hannibal said:\n\"{hannibal_text_2}\"\n\n"
                f"Gandhi, this is the final round. Can there be any consensus between you three on how to achieve world peace, or are your positions fundamentally irreconcilable? Make your final statement."
            )
            response = await gandhi_agent.chat(prompt)
            
            async for thought in response.thoughts:
                yield json.dumps({"event": "thought", "speaker": "Gandhi", "content": thought})
            
            gandhi_text_3 = ""
            async for token in response:
                gandhi_text_3 += token
                yield json.dumps({"event": "text", "speaker": "Gandhi", "content": token})
            
            yield json.dumps({"event": "turn_complete", "speaker": "Gandhi", "content": gandhi_text_3})
            await asyncio.sleep(0.5)

            # Napoleon
            yield json.dumps({"event": "status", "speaker": "Napoleon", "content": "Napoleon is presenting his final imperial verdict..."})
            prompt = (
                f"Hannibal said:\n\"{hannibal_text_2}\"\n\n"
                f"Gandhi said:\n\"{gandhi_text_3}\"\n\n"
                f"Napoleon, this is the final round. Can there be any consensus between you three on how to achieve world peace? Make your final statement."
            )
            response = await napoleon_agent.chat(prompt)
            
            async for thought in response.thoughts:
                yield json.dumps({"event": "thought", "speaker": "Napoleon", "content": thought})
            
            napoleon_text_3 = ""
            async for token in response:
                napoleon_text_3 += token
                yield json.dumps({"event": "text", "speaker": "Napoleon", "content": token})
            
            yield json.dumps({"event": "turn_complete", "speaker": "Napoleon", "content": napoleon_text_3})
            await asyncio.sleep(0.5)

            # Hannibal
            yield json.dumps({"event": "status", "speaker": "Hannibal", "content": "Hannibal is presenting Carthage's final stance..."})
            prompt = (
                f"Gandhi said:\n\"{gandhi_text_3}\"\n\n"
                f"Napoleon said:\n\"{napoleon_text_3}\"\n\n"
                f"Hannibal, this is the final round. Can there be any consensus between you three on how to achieve world peace? Make your final statement."
            )
            response = await hannibal_agent.chat(prompt)
            
            async for thought in response.thoughts:
                yield json.dumps({"event": "thought", "speaker": "Hannibal", "content": thought})
            
            hannibal_text_3 = ""
            async for token in response:
                hannibal_text_3 += token
                yield json.dumps({"event": "text", "speaker": "Hannibal", "content": token})
            
            yield json.dumps({"event": "turn_complete", "speaker": "Hannibal", "content": hannibal_text_3})
            await asyncio.sleep(0.5)

            # Moderator Conclusion
            yield json.dumps({"event": "status", "speaker": "Moderator", "content": "Moderator is summarizing the debate..."})
            
            moderator_config = LocalAgentConfig(
                system_instructions=(
                    "You are an objective historical analyst and debate moderator. "
                    "Summarize the key arguments of Mahatma Gandhi, Napoleon Bonaparte, and Hannibal Barca, "
                    "and determine whether they achieved any consensus on world peace. Keep it academic, structured, "
                    "and insightful (under 250 words)."
                )
            )
            
            async with Agent(moderator_config) as moderator:
                debate_summary_prompt = (
                    "Here is the complete debate transcript:\n\n"
                    f"Gandhi Opening: {gandhi_text}\n"
                    f"Napoleon Opening: {napoleon_text}\n"
                    f"Hannibal Opening: {hannibal_text}\n\n"
                    f"Gandhi Round 2: {gandhi_text_2}\n"
                    f"Napoleon Round 2: {napoleon_text_2}\n"
                    f"Hannibal Round 2: {hannibal_text_2}\n\n"
                    f"Gandhi Final: {gandhi_text_3}\n"
                    f"Napoleon Final: {napoleon_text_3}\n"
                    f"Hannibal Final: {hannibal_text_3}\n\n"
                    "Please summarize the debate and analyze if they reached a consensus or agreement, "
                    "or if their views remain irreconcilable."
                )
                
                response = await moderator.chat(debate_summary_prompt)
                
                async for thought in response.thoughts:
                    yield json.dumps({"event": "thought", "speaker": "Moderator", "content": thought})
                
                moderator_text = ""
                async for token in response:
                    moderator_text += token
                    yield json.dumps({"event": "text", "speaker": "Moderator", "content": token})
                
                yield json.dumps({"event": "turn_complete", "speaker": "Moderator", "content": moderator_text})

            yield json.dumps({"event": "done", "speaker": "Moderator", "content": "The debate has concluded."})

    except Exception as e:
        yield json.dumps({"event": "error", "speaker": "Moderator", "content": f"An error occurred: {str(e)}"})
