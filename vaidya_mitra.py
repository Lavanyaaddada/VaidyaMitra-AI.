import tkinter as tk
from tkinter import messagebox
import random
from PIL import Image, ImageTk

# ---------------- Disease Data ----------------
diesis_desc = {
    "Malaria": "Malaria is a mosquito-borne infectious disease...",
    "Fever": "Fever is a temporary increase in body temperature...",
    "Cold": "Common cold is a viral infection...",
    "Headache": "Headache is pain in any region of the head...",
    "Cough": "A cough is a reflex to clear your airways...",
    "Food Poisoning": "Food poisoning is an illness caused by eating contaminated food...",
    "Gastritis": "Gastritis is inflammation of the stomach lining...",
    "Asthma": "Asthma is a condition where airways narrow and swell...",
    "Arthritis": "Arthritis is swelling and tenderness of one or more joints...",
    "Tuberculosis": "Tuberculosis is a serious infectious disease affecting lungs...",
    "Allergy": "Allergies occur when immune system reacts to a substance...",
    "Conjunctivitis": "Conjunctivitis (pink eye) is inflammation of the eye membrane...",
    "Ear Infection": "Ear infection occurs when bacteria/viruses infect the ear...",
    "Tonsillitis": "Tonsillitis is inflammation of the tonsils...",
    "Back Pain": "Back pain is discomfort in the back area...",
    "Tooth Infection": "Tooth infection is a pocket of pus caused by bacteria...",
}

diesis_prec = {
    "Malaria": "Use mosquito net, stay hydrated, consult doctor",
    "Fever": "Take rest, drink fluids, consult doctor if persists",
    "Cold": "Steam inhalation, drink warm fluids, rest well",
    "Headache": "Take rest, avoid stress, stay hydrated",
    "Cough": "Drink warm water, honey, avoid cold drinks",
    "Food Poisoning": "Drink ORS, rest, avoid outside food",
    "Gastritis": "Avoid spicy foods, eat smaller meals",
    "Asthma": "Avoid dust/smoke, use inhaler if prescribed",
    "Arthritis": "Do light exercise, warm baths, consult doctor",
    "Tuberculosis": "Complete TB treatment, wear mask, ventilated rooms",
    "Allergy": "Avoid allergens, take antihistamines",
    "Conjunctivitis": "Wash eyes, don’t touch eyes, use drops",
    "Ear Infection": "Avoid inserting objects, keep ear dry",
    "Tonsillitis": "Gargle warm salt water, drink warm fluids",
    "Back Pain": "Good posture, stretching, hot/cold compress",
    "Tooth Infection": "Rinse mouth, take painkillers, visit dentist",
}

symptom_map = {
    "fever cough": "Cold",
    "fever chills sweating": "Malaria",
    "head pain stress": "Headache",
    "vomiting loose motion": "Food Poisoning",
    "stomach pain acidity": "Gastritis",
    "chest pain shortness breath": "Asthma",
    "joint pain swelling": "Arthritis",
    "weight loss night sweats": "Tuberculosis",
    "skin rash itching": "Allergy",
    "eye redness itching": "Conjunctivitis",
    "ear pain discharge": "Ear Infection",
    "sore throat fever": "Tonsillitis",
    "back pain stiffness": "Back Pain",
    "tooth pain swelling": "Tooth Infection",
}

all_keywords = sorted(list(set([word for key in symptom_map.keys() for word in key.split()]).union(set(diesis_desc.keys()))))

def predict_disease_from_symptoms(symptoms: str) -> str:
    symptoms = symptoms.lower().strip()
    for key, disease in symptom_map.items():
        if all(word in symptoms for word in key.split()):
            return disease.title()
    return "Unknown"

root = tk.Tk()
root.title("Vaidya Mitra-AI")
root.geometry("900x850")
root.config(bg="#f0f8ff")

logo_path = "logo.jpg"

first_panel = tk.Frame(root, bg="#ADD8E6")
home_panel = tk.Frame(root, bg="#ADD8E6")
chat_panel = tk.Frame(root, bg="#f0f8ff")

def show_panel(panel):
    first_panel.pack_forget()
    home_panel.pack_forget()
    chat_panel.pack_forget()
    panel.pack(fill="both", expand=True)

try:
    logo_img1 = Image.open(logo_path).resize((250, 250))
    logo_photo1 = ImageTk.PhotoImage(logo_img1)
    tk.Label(first_panel, image=logo_photo1, bg="#ADD8E6").pack(pady=30)
except:
    pass

tk.Button(first_panel, text="Start Chat", font=("Arial",14,"bold"), bg="lightgreen",
          command=lambda: show_panel(chat_panel)).pack(pady=10)

tk.Button(first_panel, text="Home", font=("Arial",14,"bold"), bg="lightblue",
          command=lambda: show_panel(home_panel)).pack(pady=10)

def search():
    user_input = entry.get().strip()
    if not user_input:
        messagebox.showwarning("Warning", "Please enter symptoms!")
        return
    disease = predict_disease_from_symptoms(user_input)
    desc = diesis_desc.get(disease,"No description")
    prec = diesis_prec.get(disease,"No precautions")

    output.config(text=f"Disease: {disease}\n\nDescription:\n{desc}\n\nPrecautions:\n{prec}")

entry = tk.Entry(chat_panel,font=("Arial",12),width=40)
entry.pack(pady=10)

tk.Button(chat_panel,text="Predict",bg="lightgreen",command=search).pack()

output = tk.Label(chat_panel,text="",wraplength=700,justify="left")
output.pack(pady=20)

show_panel(first_panel)
root.mainloop()
