import datetime
import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
api_key = os.getenv("GROQ_API_KEY")

if api_key:
    client = Groq(api_key=api_key)
    AI_AVAILABLE = True
else:
    AI_AVAILABLE = False

knowledge_base = {
    "chest pain": {
        "keywords": ["chest pain", "chest hurts", "pain in chest", "tight chest", "chest pressure"],
        "description": "Chest pain can indicate a serious cardiac or respiratory emergency and must be treated with urgency.",
        "checks": ["Monitor oxygen saturation", "Check blood pressure and pulse", "Ask about pain intensity and location"],
        "warnings": ["Possible cardiac emergency", "Shortness of breath", "Radiating pain to arm or jaw"],
        "steps": ["Call for immediate medical support", "Stay with patient", "Prepare emergency response"]
    },
    "tachycardia": {
        "keywords": ["rapid heartbeat", "fast heart", "tachycardia", "heart racing", "palpitations"],
        "description": "Tachycardia is an abnormally fast heart rate that may signal stress, dehydration, or a cardiac problem.",
        "checks": ["Measure pulse and blood pressure", "Check oxygen saturation", "Ask about recent activity or medication"],
        "warnings": ["Heart rate above 100 bpm at rest", "Dizziness alongside rapid heartbeat", "Possible arrhythmia"],
        "steps": ["Keep patient calm and still", "Inform doctor if persistent", "Document heart rate readings"]
    },
    "hypotension": {
        "keywords": ["low blood pressure", "hypotension", "blood pressure dropped", "BP low"],
        "description": "Low blood pressure can lead to reduced blood flow to vital organs and requires prompt assessment.",
        "checks": ["Measure blood pressure lying and standing", "Check for signs of dehydration", "Review recent medications"],
        "warnings": ["Dizziness or fainting", "Pale or clammy skin", "Rapid weak pulse"],
        "steps": ["Lay patient flat and elevate legs if safe", "Ensure adequate hydration", "Inform doctor if BP remains low"]
    },
    "hypertension": {
        "keywords": ["high blood pressure", "hypertension", "BP high", "blood pressure elevated"],
        "description": "A hypertensive crisis occurs when blood pressure rises to dangerous levels and can cause organ damage.",
        "checks": ["Measure blood pressure immediately", "Check for headache or vision changes", "Review medication history"],
        "warnings": ["BP above 180/120 mmHg", "Severe headache", "Vision disturbances or confusion"],
        "steps": ["Keep patient calm and resting", "Inform doctor immediately", "Do not give medication without instruction"]
    },
    "confusion": {
        "keywords": ["confusion", "confused", "disoriented", "not responding", "does not know where"],
        "description": "Confusion or disorientation can indicate neurological, metabolic, or medication-related causes.",
        "checks": ["Assess orientation to time, place, and person", "Check blood sugar levels", "Review recent medications"],
        "warnings": ["Sudden onset confusion", "Possible neurological issue", "Risk of fall or self-harm"],
        "steps": ["Ensure patient safety", "Report to doctor", "Monitor and document closely"]
    },
    "stroke": {
        "keywords": ["stroke", "facial drooping", "arm weakness", "speech difficulty", "face drooping", "slurred speech"],
        "description": "Stroke is a medical emergency where blood supply to the brain is interrupted. Every minute counts.",
        "checks": ["Use FAST assessment: Face, Arms, Speech, Time", "Check blood pressure", "Note exact time symptoms started"],
        "warnings": ["Facial drooping on one side", "Arm weakness or numbness", "Sudden speech difficulty"],
        "steps": ["Call emergency services immediately", "Do not give food or water", "Keep patient still and calm", "Document time of symptom onset"]
    },
    "seizure": {
        "keywords": ["seizure", "convulsion", "fitting", "shaking uncontrollably", "epilepsy"],
        "description": "A seizure is a sudden burst of electrical activity in the brain causing uncontrolled movements.",
        "checks": ["Note duration and type of movements", "Check for injury", "Assess consciousness after seizure"],
        "warnings": ["Seizure lasting more than 5 minutes", "No recovery of consciousness", "Repeated seizures"],
        "steps": ["Protect patient from injury", "Do not restrain or put anything in mouth", "Time the seizure", "Call for help if first seizure or prolonged"]
    },
    "unconscious": {
        "keywords": ["unconscious", "unresponsive", "not waking", "collapsed", "fainted", "loss of consciousness"],
        "description": "Loss of consciousness requires immediate assessment to identify the cause and prevent further harm.",
        "checks": ["Check responsiveness", "Check breathing and pulse", "Look for signs of injury"],
        "warnings": ["No breathing detected", "No pulse", "Suspected head injury"],
        "steps": ["Call for emergency help immediately", "Begin CPR if no breathing and no pulse", "Place in recovery position if breathing"]
    },
    "severe headache": {
        "keywords": ["severe headache", "worst headache", "thunderclap headache", "sudden headache", "head pain"],
        "description": "A sudden severe headache can indicate a serious neurological emergency.",
        "checks": ["Ask about onset and severity", "Check blood pressure", "Assess for neck stiffness"],
        "warnings": ["Sudden thunderclap headache", "Neck stiffness", "High blood pressure with headache"],
        "steps": ["Keep patient in quiet dark room", "Inform doctor immediately", "Do not give medication without instruction"]
    },
    "dizziness": {
        "keywords": ["dizziness", "dizzy", "lightheaded", "light-headed", "vertigo", "spinning"],
        "description": "Dizziness is a sensation of spinning or imbalance that can have circulatory or neurological causes.",
        "checks": ["Check blood pressure lying and standing", "Assess hydration status", "Check blood sugar if diabetic"],
        "warnings": ["Risk of fainting", "Sudden weakness alongside dizziness", "Dizziness with chest pain"],
        "steps": ["Assist patient to safe seated position", "Prevent fall risk", "Inform senior staff if persistent"]
    },
    "shortness of breath": {
        "keywords": ["shortness of breath", "breathing difficulty", "can't breathe", "breathless", "difficulty breathing"],
        "description": "Difficulty breathing can indicate respiratory, cardiac, or anxiety-related causes.",
        "checks": ["Check oxygen saturation", "Count respiratory rate", "Listen to breath sounds if trained"],
        "warnings": ["Oxygen saturation below 94%", "Rapid shallow breathing", "Blue tinge to lips or fingertips"],
        "steps": ["Sit patient upright", "Apply oxygen if available and instructed", "Call for medical support immediately"]
    },
    "choking": {
        "keywords": ["choking", "can't swallow", "food stuck", "airway blocked", "not breathing after eating"],
        "description": "Choking is a life-threatening emergency where the airway is partially or fully blocked.",
        "checks": ["Ask if patient can speak or cough", "Assess severity of blockage", "Check skin color for cyanosis"],
        "warnings": ["Complete airway obstruction", "Patient cannot speak or breathe", "Loss of consciousness from choking"],
        "steps": ["Encourage coughing if partial blockage", "Perform back blows and abdominal thrusts if fully blocked", "Call emergency services if unresolved"]
    },
    "low oxygen": {
        "keywords": ["low oxygen", "low saturation", "SpO2 low", "oxygen dropping", "saturation dropping"],
        "description": "Low oxygen saturation indicates the blood is not carrying enough oxygen.",
        "checks": ["Verify pulse oximeter reading", "Check respiratory rate", "Check airway is clear"],
        "warnings": ["SpO2 below 90% is critical", "Cyanosis present", "Altered consciousness due to hypoxia"],
        "steps": ["Reposition patient upright", "Apply supplemental oxygen if instructed", "Call doctor immediately"]
    },
    "fever": {
        "keywords": ["fever", "high temperature", "hyperthermia", "temperature elevated", "feels hot"],
        "description": "Fever is a body temperature above 38°C and often signals infection or inflammatory response.",
        "checks": ["Measure temperature accurately", "Check for source of infection", "Monitor blood pressure and pulse"],
        "warnings": ["Temperature above 39.5°C", "Fever with confusion or rash", "Signs of sepsis alongside fever"],
        "steps": ["Encourage fluid intake if patient can swallow", "Apply cooling measures if instructed", "Inform doctor and document temperature"]
    },
    "hypoglycemia": {
        "keywords": ["low blood sugar", "hypoglycemia", "blood sugar low", "glucose low", "sugar dropped"],
        "description": "Hypoglycemia occurs when blood sugar falls below normal levels and can quickly affect brain function.",
        "checks": ["Measure blood glucose immediately", "Assess level of consciousness", "Check for shaking or sweating"],
        "warnings": ["Blood glucose below 4 mmol/L", "Patient confused or unresponsive", "Seizure risk with severe hypoglycemia"],
        "steps": ["Give fast-acting sugar if conscious and can swallow", "Do not give anything by mouth if unconscious", "Recheck blood glucose after 15 minutes"]
    },
    "hyperglycemia": {
        "keywords": ["high blood sugar", "hyperglycemia", "blood sugar high", "glucose high", "sugar elevated"],
        "description": "Hyperglycemia is elevated blood sugar that can lead to serious complications if untreated.",
        "checks": ["Measure blood glucose", "Check for fruity breath odor", "Assess hydration status"],
        "warnings": ["Blood glucose above 15 mmol/L", "Signs of diabetic ketoacidosis", "Vomiting with high glucose"],
        "steps": ["Encourage water intake if conscious", "Inform doctor with glucose reading", "Monitor closely and recheck"]
    },
    "dehydration": {
        "keywords": ["dehydration", "not drinking", "very thirsty", "dry mouth", "no urine output"],
        "description": "Dehydration occurs when fluid loss exceeds intake and can affect blood pressure and organ function.",
        "checks": ["Check skin turgor and mucous membranes", "Monitor urine output and color", "Measure blood pressure"],
        "warnings": ["Dark concentrated urine or no urine", "Sunken eyes or dry skin", "Low blood pressure with dehydration"],
        "steps": ["Encourage oral fluids if safe", "Inform doctor if severe", "Document fluid intake and output"]
    },
    "nausea and vomiting": {
        "keywords": ["nausea", "vomiting", "feeling sick", "throwing up", "cannot keep food down"],
        "description": "Persistent nausea and vomiting can lead to dehydration and may indicate various causes.",
        "checks": ["Assess frequency and content of vomiting", "Check hydration status", "Review recent medications"],
        "warnings": ["Blood in vomit", "Signs of dehydration", "Vomiting after head injury"],
        "steps": ["Position patient to prevent aspiration", "Offer small sips of water if tolerated", "Inform doctor if prolonged"]
    },
    "fall": {
        "keywords": ["fall", "fell down", "patient fell", "found on floor", "slipped"],
        "description": "A patient fall requires immediate assessment for injury especially in elderly patients.",
        "checks": ["Check for pain, swelling, or deformity", "Assess consciousness", "Check blood pressure before moving"],
        "warnings": ["Head injury suspected", "Possible fracture", "Patient on blood thinners"],
        "steps": ["Do not move patient if spinal injury suspected", "Call for assistance before moving", "Complete fall incident report"]
    },
    "bleeding": {
        "keywords": ["bleeding", "wound", "blood loss", "cut", "laceration", "hemorrhage"],
        "description": "Significant bleeding requires prompt action to control blood loss and prevent shock.",
        "checks": ["Assess location and severity of bleeding", "Check blood pressure and pulse", "Look for signs of shock"],
        "warnings": ["Rapid or uncontrolled bleeding", "Signs of shock", "Internal bleeding suspected"],
        "steps": ["Apply direct pressure to wound", "Elevate injured area if possible", "Call for medical support if uncontrolled"]
    },
    "fracture": {
        "keywords": ["fracture", "broken bone", "bone pain", "can't move arm", "can't move leg", "snapping sound"],
        "description": "A fracture requires careful immobilization and assessment to prevent further injury.",
        "checks": ["Assess location and severity of pain", "Check circulation below injury", "Look for deformity or swelling"],
        "warnings": ["Open fracture with bone visible", "Loss of circulation below fracture", "Hip fracture in elderly"],
        "steps": ["Immobilize the injured area", "Apply ice pack wrapped in cloth", "Call for medical support"]
    },
    "burn": {
        "keywords": ["burn", "burned", "scalded", "hot liquid spill", "chemical burn", "skin burn"],
        "description": "Burns damage the skin and require immediate cooling and assessment of severity.",
        "checks": ["Assess size and depth of burn", "Check for airway involvement", "Monitor pain level and vital signs"],
        "warnings": ["Burns covering large body surface area", "Airway burn suspected", "Chemical or electrical burn"],
        "steps": ["Cool burn with cool running water for 20 minutes", "Do not use ice or creams", "Cover loosely with clean dressing"]
    },
    "allergic reaction": {
        "keywords": ["allergic reaction", "allergy", "anaphylaxis", "swelling of throat", "hives", "rash after medication"],
        "description": "Anaphylaxis is a severe life-threatening allergic reaction requiring immediate action.",
        "checks": ["Check for swelling of face or throat", "Assess breathing and blood pressure", "Identify possible allergen"],
        "warnings": ["Airway swelling is life-threatening", "Rapid drop in blood pressure", "Hives with breathing difficulty"],
        "steps": ["Call emergency services immediately", "Use adrenaline auto-injector if available", "Lay patient flat with legs elevated"]
    },
    "anxiety": {
        "keywords": ["anxiety", "panic attack", "panic", "hyperventilating", "very anxious", "overwhelmed"],
        "description": "A panic attack causes intense physical symptoms that feel threatening but are not directly dangerous.",
        "checks": ["Assess breathing rate", "Check pulse and blood pressure", "Rule out cardiac or respiratory cause"],
        "warnings": ["Hyperventilation causing fainting", "Chest pain alongside anxiety", "First panic attack in elderly"],
        "steps": ["Speak calmly and reassure patient", "Guide slow controlled breathing", "Inform doctor if first episode"]
    },
    "aggression": {
        "keywords": ["aggressive", "agitation", "violent", "threatening", "agitated", "combative"],
        "description": "Aggression can have medical causes including pain, confusion, or medication effects.",
        "checks": ["Assess for underlying medical cause", "Check blood sugar and vital signs", "Review recent medications"],
        "warnings": ["Risk of harm to patient or staff", "Sudden aggression with no history", "Aggression with confusion"],
        "steps": ["Ensure your own safety first", "Speak calmly", "Call for assistance", "Do not restrain without authorization"]
    },
    "suicidal thoughts": {
        "keywords": ["suicidal", "wants to die", "self harm", "hurting themselves", "doesn't want to live"],
        "description": "Expressions of suicidal thoughts must always be taken seriously and require immediate support.",
        "checks": ["Ask directly about thoughts of self-harm", "Assess immediate risk", "Check mental health history"],
        "warnings": ["Immediate risk of self-harm", "Access to medications or sharp objects", "Previous suicide attempts"],
        "steps": ["Stay with patient, do not leave alone", "Remove access to harmful objects if safe", "Inform doctor immediately"]
    },
    "sepsis": {
        "keywords": ["sepsis", "infection spreading", "signs of sepsis", "suspected sepsis", "septic"],
        "description": "Sepsis is a life-threatening response to infection that can rapidly lead to organ failure.",
        "checks": ["Check temperature, pulse, and blood pressure", "Assess respiratory rate", "Look for source of infection"],
        "warnings": ["High fever or abnormally low temperature", "Heart rate above 90 with infection", "Confusion with infection"],
        "steps": ["Inform doctor immediately", "Prepare for blood cultures", "Monitor vital signs every 15 minutes"]
    },
    "urinary tract infection": {
        "keywords": ["urinary tract infection", "UTI", "burning urination", "frequent urination", "cloudy urine"],
        "description": "UTIs in elderly patients often present with confusion or falls rather than classic symptoms.",
        "checks": ["Check urine color and odor", "Assess for fever and confusion", "Check hydration status"],
        "warnings": ["Confusion in elderly may indicate UTI", "Signs of kidney infection", "Urine retention with infection"],
        "steps": ["Encourage fluid intake if safe", "Collect urine sample", "Inform doctor for antibiotic assessment"]
    },
    "wound infection": {
        "keywords": ["wound infection", "infected wound", "wound smells", "pus in wound", "wound red and warm"],
        "description": "A wound infection can spread rapidly and requires prompt assessment and treatment.",
        "checks": ["Assess wound for redness and discharge", "Check patient temperature", "Note wound odor"],
        "warnings": ["Red streaking from wound", "Fever alongside wound infection", "Signs of sepsis"],
        "steps": ["Clean and dress wound following protocol", "Inform doctor", "Document wound appearance", "Monitor for spreading"]
    },
    "sudden deterioration": {
        "keywords": ["sudden deterioration", "getting worse", "rapid decline", "condition changed", "sudden change"],
        "description": "Sudden deterioration requires immediate systematic assessment to identify the cause.",
        "checks": ["Perform ABCDE assessment", "Check all vital signs immediately", "Compare with previous readings"],
        "warnings": ["Sudden change in conscious level", "Vital signs outside normal range", "Patient reports something feels wrong"],
        "steps": ["Call for senior nurse or doctor immediately", "Stay with patient", "Prepare for emergency response", "Document time and observations"]
    }
}


def get_fallback_response(situation):
    situation_lower = situation.lower()
    checks = ["Check vital signs (BP, pulse, temperature)", "Observe patient condition"]
    warnings = []
    steps = ["Document observations"]
    description = ""

    for condition, data in knowledge_base.items():
        for keyword in data["keywords"]:
            if keyword in situation_lower:
                if not description:
                    description = data["description"]
                checks.extend(data["checks"])
                warnings.extend(data["warnings"])
                steps.extend(data["steps"])
                break

    if not warnings:
        warnings.append("Monitor for any sudden deterioration")
        steps.append("Inform senior staff if unsure")

    checks = list(dict.fromkeys(checks))
    warnings = list(dict.fromkeys(warnings))
    steps = list(dict.fromkeys(steps))

    return description, checks, warnings, steps


def generate_ai_response(nurse_name, patient_name, situation):
    prompt = f"""
You are a clinical nursing support assistant helping a nurse named {nurse_name} with a patient named {patient_name}.

The nurse describes this situation:
"{situation}"

Respond in this exact format:

DESCRIPTION:
One sentence explaining what this condition is.

SUGGESTED CHECKS:
- check 1
- check 2
- check 3

WARNING SIGNS:
- warning 1
- warning 2

NEXT STEPS:
- step 1
- step 2
- step 3

Keep it practical, clear, and suitable for a nursing context.
End with this line exactly:
Note: This is a structured guidance tool for educational purposes only.
"""
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=500
        )
        return response.choices[0].message.content
    except Exception as e:
        print(f"AI Error: {e}")
        return None


def format_fallback(nurse_name, patient_name, situation, description, checks, warnings, steps):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"""
--- AI Nurse Assistant ---
Patient: {patient_name} | Nurse: {nurse_name} | {timestamp}

Situation:
{situation}

{description}

Suggested Checks:
- {(chr(10) + '- ').join(checks)}

Warning Signs:
- {(chr(10) + '- ').join(warnings)}

Next Steps:
- {(chr(10) + '- ').join(steps)}

Note: This is a structured guidance tool for educational purposes only.
"""


def generate_response(nurse_name, patient_name, situation):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if AI_AVAILABLE:
        print("\n(Getting AI response...)\n")
        ai_output = generate_ai_response(nurse_name, patient_name, situation)
        if ai_output:
            return f"""
--- AI Nurse Assistant ---
Patient: {patient_name} | Nurse: {nurse_name} | {timestamp}

Situation:
{situation}

{ai_output}
"""

    description, checks, warnings, steps = get_fallback_response(situation)
    return format_fallback(nurse_name, patient_name, situation, description, checks, warnings, steps)


def save_case(nurse_name, patient_name, situation, response):
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("cases.txt", "a") as file:
        file.write(f"\n--- Case Logged ---\n")
        file.write(f"Time: {timestamp}\n")
        file.write(f"Nurse: {nurse_name} | Patient: {patient_name}\n")
        file.write(f"Situation: {situation}\n")
        file.write(f"Response:\n{response}\n")
        file.write(f"{'-'*40}\n")


def view_logs():
    try:
        with open("cases.txt", "r") as file:
            print(file.read())
    except FileNotFoundError:
        print("No cases logged yet.")


def main():
    print("=== AI Nurse Assistant ===")
    if not AI_AVAILABLE:
        print("(Running in offline mode - AI not configured)\n")

    nurse_name = input("Your name (nurse): ").strip()
    patient_name = input("Patient name: ").strip()

    while True:
        print("\n1) New case\n2) View logs\n3) Exit")
        choice = input("Choose: ").strip()

        if choice == "3":
            print("Goodbye.")
            break
        elif choice == "2":
            view_logs()
        elif choice == "1":
            situation = input("Describe the patient situation: ").strip()
            if situation:
                output = generate_response(nurse_name, patient_name, situation)
                print(output)
                save_case(nurse_name, patient_name, situation, output)
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()