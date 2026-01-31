# Skincare routine based on skin type with dermatology research

import json
from datetime import datetime

INGREDIENT_DATABASE = {
    'acne': {
        'actives': ['salicylic acid', 'benzoyl peroxide', 'niacinamide', 'tea tree oil'],
        'avoid': ['heavy oils', 'coconut oil', 'alcohol'],
        'description': 'Helps unclog pores and reduce inflammation'
    },
    'dark_spots': {
        'actives': ['vitamin c', 'niacinamide', 'alpha arbutin', 'kojic acid', 'azelaic acid'],
        'avoid': ['harsh scrubs'],
        'description': 'Reduces hyperpigmentation and evens skin tone'
    },
    'wrinkles': {
        'actives': ['retinol', 'peptides', 'hyaluronic acid', 'vitamin c'],
        'avoid': ['harsh exfoliants'],
        'description': 'Boosts collagen and reduces fine lines'
    },
    'dryness': {
        'actives': ['hyaluronic acid', 'ceramides', 'glycerin', 'squalane'],
        'avoid': ['alcohol', 'fragrance'],
        'description': 'Hydrates and repairs skin barrier'
    },
    'sensitivity': {
        'actives': ['centella asiatica', 'niacinamide', 'ceramides', 'aloe vera'],
        'avoid': ['fragrance', 'essential oils', 'alcohol', 'strong acids'],
        'description': 'Calms and soothes irritated skin'
    },
    'oiliness': {
        'actives': ['niacinamide', 'salicylic acid', 'zinc'],
        'avoid': ['heavy creams', 'coconut oil'],
        'description': 'Controls sebum production'
    }
}

PRODUCT_RECOMMENDATIONS = {
    'cleanser': {
        'oily': 'Foaming cleanser with salicylic acid',
        'dry': 'Creamy, hydrating cleanser',
        'combination': 'Gentle gel cleanser',
        'sensitive': 'Fragrance-free, gentle cleanser'
    },
    'treatment': {
        'acne': 'Spot treatment with benzoyl peroxide or salicylic acid',
        'dark_spots': 'Vitamin C serum or niacinamide',
        'wrinkles': 'Retinol serum (start with 0.25%)',
        'dryness': 'Hyaluronic acid serum',
        'sensitivity': 'Centella or barrier repair serum',
        'oiliness': 'Niacinamide serum'
    },
    'moisturizer': {
        'oily': 'Lightweight gel moisturizer',
        'dry': 'Rich cream with ceramides',
        'combination': 'Light lotion',
        'sensitive': 'Fragrance-free barrier cream'
    },
    'sunscreen': 'Broad spectrum SPF 50+ (mineral for sensitive skin, chemical for others)'
}

class SkincareRecommender:
    def __init__(self):
        self.user_profile = {}
        
    def welcome(self):
        """Display welcome message"""
        print("-" * 70)
        print("SKINCARE RECOMMENDATION SYSTEM")
        print("-" * 70)
        print("Get personalized skincare recommendations based on dermatology research")
        print("-" * 70 + "\n")
    
    def assess_skin_type(self):
        """Questionnaire to determine skin type"""
        print("STEP 1: Skin Type Assessment")
        print("-" * 70)
        print("\nHow does your skin feel 2-3 hours after washing your face?")
        print("1. Tight and flaky")
        print("2. Oily all over, especially T-zone")
        print("3. Oily in T-zone, normal/dry on cheeks")
        print("4. Comfortable, not too oily or dry")
        print("5. Easily irritated, red, or itchy")
        
        choice = input("\nYour answer (1-5): ").strip()
        
        skin_types = {
            '1': 'dry',
            '2': 'oily',
            '3': 'combination',
            '4': 'normal',
            '5': 'sensitive'
        }
        
        self.user_profile['skin_type'] = skin_types.get(choice, 'combination')
        print(f"✓ Your skin type: {self.user_profile['skin_type'].upper()}\n")
    
    def identify_concerns(self):
        """Let user select skin concerns"""
        print("STEP 2: Skin Concerns")
        print("-" * 70)
        print("Select all concerns that apply (comma-separated numbers):")
        print("1. Acne/Breakouts")
        print("2. Dark spots/Hyperpigmentation")
        print("3. Wrinkles/Fine lines")
        print("4. Dryness/Dehydration")
        print("5. Redness/Sensitivity")
        print("6. Excess oil")
        
        concerns_map = {
            '1': 'acne',
            '2': 'dark_spots',
            '3': 'wrinkles',
            '4': 'dryness',
            '5': 'sensitivity',
            '6': 'oiliness'
        }
        
        choices = input("\nYour choices (e.g., 1,3,5): ").strip().split(',')
        self.user_profile['concerns'] = [concerns_map[c.strip()] for c in choices if c.strip() in concerns_map]
        
        if not self.user_profile['concerns']:
            self.user_profile['concerns'] = ['general_maintenance']
        
        print(f"✓ Concerns noted: {', '.join(self.user_profile['concerns'])}\n")
    
    def get_frequency(self):
        """Ask about routine frequency"""
        print("STEP 3: Routine Frequency")
        print("-" * 70)
        print("How many times per day can you commit to a skincare routine?")
        print("1. Once (simplified)")
        print("2. Twice (morning and night)")
        
        choice = input("\nYour answer (1-2): ").strip()
        self.user_profile['frequency'] = 2 if choice == '2' else 1
        print(f"✓ Routine frequency: {self.user_profile['frequency']}x per day\n")
    
    def generate_recommendations(self):
        """Generate personalized recommendations and store as text"""
        skin_type = self.user_profile['skin_type']
        concerns = self.user_profile['concerns']
        
        # We build a list of strings and join them at the end
        lines = []
        lines.append("### 🧪 ESSENTIAL ROUTINE")
        lines.append(f"**1. CLEANSER:** {PRODUCT_RECOMMENDATIONS['cleanser'][skin_type]}")
        lines.append(f"**2. MOISTURIZER:** {PRODUCT_RECOMMENDATIONS['moisturizer'][skin_type]}")
        lines.append(f"**3. SUNSCREEN (AM only):** {PRODUCT_RECOMMENDATIONS['sunscreen']}")

        lines.append("\n### 📅 DAILY SCHEDULE")
        lines.append("**MORNING:**")
        lines.append("1. Cleanser -> 2. Treatment -> 3. Moisturizer -> 4. **Sunscreen**")
        
        if self.user_profile['frequency'] == 2:
            lines.append("\n**NIGHT:**")
            lines.append("1. Cleanser -> 2. Treatment -> 3. Moisturizer")
        
        lines.append("\n### 💡 EXPERT TIPS")
        lines.append("* Introduce new products **one at a time**.")
        lines.append("* Patch test on your inner arm first.")
        lines.append("* Results typically take 4-12 weeks to appear.")
        
        # Store the final text so app.py can see it
        self.recommendation_text = "\n".join(lines)
        
        # Important tips
        print("\n\nIMPORTANT TIPS:")
        print("-" * 70)
        print("• Introduce new products ONE AT A TIME (wait 2 weeks between)")
        print("• Start actives slowly (2-3x per week, then increase)")
        print("• ALWAYS wear sunscreen during the day (reapply every 2 hours)")
        print("• If using retinol, start with lowest % and use at night only")
        print("• Patch test new products on inner arm first")
        print("• See results in 4-12 weeks (be patient!)")
        
        # When to see a dermatologist
        print("\n\nSEE A DERMATOLOGIST IF:")
        print("-" * 70)
        print("• Severe acne with cysts or nodules")
        print("• Skin concerns affecting quality of life")
        print("• Products aren't working after 3 months")
        print("• Experiencing severe irritation or allergic reactions")
        print("• Need prescription treatments (tretinoin, antibiotics, etc.)")
    
    def save_profile(self):
        """Save user profile to file"""
        self.user_profile['date'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        filename = f"skincare_profile_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        with open(filename, 'w') as f:
            json.dump(self.user_profile, f, indent=4)
        
        print(f"\n✓ Your profile saved to '{filename}'")
    
    def run(self):
        """Main program flow"""
        self.welcome()
        self.assess_skin_type()
        self.identify_concerns()
        self.get_frequency()
        self.generate_recommendations()
        
        save = input("\n\nSave your profile? (y/n): ").strip().lower()
        if save == 'y':
            self.save_profile()
        
        print("\n" + "-" * 70)
        print("Thank you for using the Skincare Recommendation System!")
        print("-" * 70)

# Run the program
if __name__ == "__main__":
    app = SkincareRecommender()
    app.run()
 



