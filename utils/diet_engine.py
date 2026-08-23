import random

# Enhanced Database with Macros (Protein, Carbs, Fats)
FOOD_DB = {
    'breakfast': [
        {'name': 'Oats Upma with Veggies', 'cal': 300, 'prot': 10, 'carbs': 50, 'fats': 5, 'type': 'Veg', 'img': 'https://images.pexels.com/photos/543730/pexels-photo-543730.jpeg'},
        {'name': 'Paneer Paratha + Curd', 'cal': 450, 'prot': 18, 'carbs': 45, 'fats': 20, 'type': 'Veg', 'img': 'https://images.pexels.com/photos/20408462/pexels-photo-20408462.jpeg'},
        {'name': 'Boiled Eggs + Toast', 'cal': 350, 'prot': 20, 'carbs': 30, 'fats': 15, 'type': 'Non-Veg', 'img': 'https://images.pexels.com/photos/824635/pexels-photo-824635.jpeg'},
        {'name': 'Masala Omelette', 'cal': 400, 'prot': 22, 'carbs': 10, 'fats': 25, 'type': 'Non-Veg', 'img': 'https://images.unsplash.com/photo-1510693206972-df098062cb71?q=80&w=400'},
        {'name': 'Idli + Coconut Chutney', 'cal': 150, 'prot': 6, 'carbs': 30, 'fats': 2, 'type': 'Veg', 'img': 'https://images.unsplash.com/photo-1589301760014-d929f3979dbc?auto=format&fit=crop&q=80&w=400'},
        {'name': 'Poha with Peanuts', 'cal': 280, 'prot': 6, 'carbs': 50, 'fats': 8, 'type': 'Veg', 'img': 'https://images.pexels.com/photos/30769669/pexels-photo-30769669.jpeg'},
        {'name': 'Besan Chilla (Gram Flour)', 'cal': 220, 'prot': 12, 'carbs': 30, 'fats': 8, 'type': 'Veg', 'img': 'https://media.istockphoto.com/id/1158833399/photo/chilla-or-besan-cheela-or-veg-omelette.jpg?s=2048x2048&w=is&k=20&c=s8ArutpUEqcXJXfZi1DM9eGv-2nL5oKBbVSXa1HsdNQ='},
        {'name': 'Methi Thepla + Curd', 'cal': 380, 'prot': 9, 'carbs': 48, 'fats': 14, 'type': 'Veg', 'img': 'https://media.istockphoto.com/id/1307253080/photo/methi-paratha.jpg?s=2048x2048&w=is&k=20&c=wKS2RbJB-7pXHN6rUnj4H_bcLePaFswoff-tMTHw-3M='},
        {'name': 'Moomg Dal Chilla', 'cal': 200, 'prot': 14, 'carbs': 28, 'fats': 5, 'type': 'Veg', 'img': 'https://www.indianveggiedelight.com/wp-content/uploads/2023/03/moong-dal-chilla.jpg'},
        {'name': 'Chicken Keema + Pav', 'cal': 500, 'prot': 30, 'carbs': 40, 'fats': 20, 'type': 'Non-Veg', 'img': 'https://vismaifood.com/storage/app/uploads/public/e12/fd6/127/thumb__700_0_0_0_auto.jpg'},
        {'name': 'Sprouts Salad', 'cal': 180, 'prot': 12, 'carbs': 32, 'fats': 1, 'type': 'Veg', 'img': 'https://images.pexels.com/photos/5182123/pexels-photo-5182123.jpeg'}
    ],  
    'lunch': [
        {'name': 'Dal Tadka + Jeera Rice', 'cal': 500, 'prot': 15, 'carbs': 70, 'fats': 12, 'type': 'Veg', 'img': 'https://images.unsplash.com/photo-1546833999-b9f581a1996d?q=80&w=400'},
        {'name': 'Grilled Chicken Salad', 'cal': 400, 'prot': 40, 'carbs': 15, 'fats': 15, 'type': 'Non-Veg', 'img': 'https://images.unsplash.com/photo-1546069901-ba9599a7e63c?q=80&w=400'},
        {'name': 'Rajma Chawal', 'cal': 600, 'prot': 20, 'carbs': 80, 'fats': 15, 'type': 'Veg', 'img': 'https://images.unsplash.com/photo-1565557623262-b51c2513a641?q=80&w=400'},
        {'name': 'Chicken Curry + 2 Roti', 'cal': 550, 'prot': 35, 'carbs': 40, 'fats': 20, 'type': 'Non-Veg', 'img': 'https://images.pexels.com/photos/31249589/pexels-photo-31249589.jpeg'},
       
        {'name': 'Grilled Chicken Salad', 'cal': 350, 'prot': 40, 'carbs': 15, 'fats': 15, 'type': 'Non-Veg', 'img': 'https://images.unsplash.com/photo-1546069901-ba9599a7e63c?auto=format&fit=crop&q=80&w=400'},
        {'name': 'Rajma Chawal', 'cal': 550, 'prot': 18, 'carbs': 80, 'fats': 12, 'type': 'Veg', 'img': 'https://images.unsplash.com/photo-1565557623262-b51c2513a641?auto=format&fit=crop&q=80&w=400'},
        {'name': 'Chicken Curry + 2 Roti', 'cal': 520, 'prot': 35, 'carbs': 40, 'fats': 20, 'type': 'Non-Veg', 'img': 'https://images.unsplash.com/photo-1603894584373-5ac82b2ae398?auto=format&fit=crop&q=80&w=400'},
        {'name': 'Palak Paneer + 2 Roti', 'cal': 480, 'prot': 18, 'carbs': 40, 'fats': 25, 'type': 'Veg', 'img': 'https://images.pexels.com/photos/8625948/pexels-photo-8625948.jpeg'},
        {'name': 'Chole Bhature (Cheat Meal)', 'cal': 700, 'prot': 16, 'carbs': 85, 'fats': 30, 'type': 'Veg', 'img': 'https://images.unsplash.com/photo-1626132647523-66f5bf380027?auto=format&fit=crop&q=80&w=400'},
        {'name': 'Fish Curry + Rice', 'cal': 450, 'prot': 30, 'carbs': 50, 'fats': 15, 'type': 'Non-Veg', 'img': 'https://images.pexels.com/photos/14831530/pexels-photo-14831530.jpeg'},
        {'name': 'Bhindi Masala + 2 Chapati', 'cal': 300, 'prot': 8, 'carbs': 45, 'fats': 10, 'type': 'Veg', 'img': 'https://www.whiskaffair.com/wp-content/uploads/2020/11/Bhindi-Masala-2-1.jpg'},
        {'name': 'Egg Curry + Rice', 'cal': 480, 'prot': 20, 'carbs': 55, 'fats': 18, 'type': 'Non-Veg', 'img': 'https://images.pexels.com/photos/9110581/pexels-photo-9110581.jpeg'},
        {'name': 'Curd Rice with Pickle', 'cal': 350, 'prot': 8, 'carbs': 50, 'fats': 10, 'type': 'Veg', 'img': 'https://www.vegrecipesofindia.com/wp-content/uploads/2016/07/curd-rice-2-500x375.jpg'},
        {'name': 'Soybean Curry ', 'cal': 400, 'prot': 25, 'carbs': 40, 'fats': 12, 'type': 'Veg', 'img': 'https://www.indianhealthyrecipes.com/wp-content/uploads/2021/05/soya-chunks-curry.jpg'},
        {'name': 'Mutton Biryani (Portion Control)', 'cal': 650, 'prot': 35, 'carbs': 70, 'fats': 25, 'type': 'Non-Veg', 'img': 'https://images.unsplash.com/photo-1631515243349-e0cb75fb8d3a?auto=format&fit=crop&q=80&w=400'}
    ],
    'snack': [
        {'name': 'Green Tea + Roasted Chana', 'cal': 150, 'prot': 8, 'carbs': 20, 'fats': 3, 'type': 'Veg', 'img': 'https://images.unsplash.com/photo-1594631252845-29fc4cc8cde9?q=80&w=400'},
        {'name': 'Fruit Bowl', 'cal': 120, 'prot': 2, 'carbs': 28, 'fats': 0, 'type': 'Veg', 'img': 'https://images.pexels.com/photos/1132047/pexels-photo-1132047.jpeg'},
        {'name': 'Protein Shake', 'cal': 200, 'prot': 25, 'carbs': 10, 'fats': 5, 'type': 'Veg', 'img': 'https://images.pexels.com/photos/103566/pexels-photo-103566.jpeg'},
        {'name': 'Green Tea + Roasted Chana', 'cal': 120, 'prot': 8, 'carbs': 20, 'fats': 3, 'type': 'Veg', 'img': 'https://images.unsplash.com/photo-1594631252845-29fc4cc8cde9?auto=format&fit=crop&q=80&w=400'},
        {'name': 'Seasonal Fruit Bowl', 'cal': 100, 'prot': 2, 'carbs': 25, 'fats': 0, 'type': 'Veg', 'img': 'https://images.pexels.com/photos/35057803/pexels-photo-35057803.jpeg'},
        {'name': 'Peanut Butter Toast', 'cal': 250, 'prot': 10, 'carbs': 20, 'fats': 15, 'type': 'Veg', 'img': 'https://images.pexels.com/photos/7936669/pexels-photo-7936669.jpeg'},
        {'name': 'Corn Chaat', 'cal': 150, 'prot': 5, 'carbs': 30, 'fats': 2, 'type': 'Veg', 'img': 'https://instamart-media-assets.swiggy.com/swiggy/image/upload/fl_lossy,f_auto,q_auto,h_960,w_960//InstamartAssets/Receipes/sweet_corn_chaat.webp'},
        {'name': 'Makhana (Roasted Foxnuts)', 'cal': 120, 'prot': 4, 'carbs': 20, 'fats': 4, 'type': 'Veg', 'img': 'https://images.pexels.com/photos/7051132/pexels-photo-7051132.jpeg'},
        {'name': 'Dhokla (2 pcs)', 'cal': 160, 'prot': 6, 'carbs': 25, 'fats': 4, 'type': 'Veg', 'img': 'https://www.indianhealthyrecipes.com/wp-content/uploads/2020/10/khaman-dhokla-recipe.jpg'},
        {'name': 'Chicken Tikka (4 pcs)', 'cal': 250, 'prot': 30, 'carbs': 5, 'fats': 10, 'type': 'Non-Veg', 'img': 'https://images.unsplash.com/photo-1599487488170-d11ec9c172f0?auto=format&fit=crop&q=80&w=400'},
        {'name': 'Buttermilk (Chaas)', 'cal': 50, 'prot': 3, 'carbs': 5, 'fats': 2, 'type': 'Veg', 'img': 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ_uAi2oZXtfEUlx7U2D6dVu8SqjAkpBcsATA&s'},
        {'name': 'Almonds & Walnuts (Handful)', 'cal': 200, 'prot': 6, 'carbs': 6, 'fats': 18, 'type': 'Veg', 'img': 'https://images.pexels.com/photos/1013420/pexels-photo-1013420.jpeg'}
    ],
    'dinner': [
        {'name': 'Soya Chunks Curry', 'cal': 350, 'prot': 25, 'carbs': 30, 'fats': 10, 'type': 'Veg', 'img': 'https://images.pexels.com/photos/6805069/pexels-photo-6805069.jpeg'},
        {'name': 'Grilled Fish + Veggies', 'cal': 400, 'prot': 35, 'carbs': 10, 'fats': 15, 'type': 'Non-Veg', 'img': 'https://images.pexels.com/photos/725991/pexels-photo-725991.jpeg'},
        {'name': 'Paneer Tikka + Salad', 'cal': 300, 'prot': 20, 'carbs': 15, 'fats': 18, 'type': 'Veg', 'img': 'https://images.pexels.com/photos/33430558/pexels-photo-33430558.jpeg'},
        {'name': 'Grilled Fish + Steamed Veggies', 'cal': 350, 'prot': 35, 'carbs': 10, 'fats': 12, 'type': 'Non-Veg', 'img': 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTVWKHa2Vf9FeH70gsR-6k6v5SSnrPdX-N3NA&s'},
        
        {'name': 'Dal Khichdi (Light)', 'cal': 350, 'prot': 12, 'carbs': 55, 'fats': 8, 'type': 'Veg', 'img': 'https://www.indianhealthyrecipes.com/wp-content/uploads/2018/07/moong-dal-khichdi-recipe.jpg'},
        {'name': 'Chicken Stew + Appam', 'cal': 450, 'prot': 30, 'carbs': 40, 'fats': 15, 'type': 'Non-Veg', 'img': 'https://images.pexels.com/photos/10338448/pexels-photo-10338448.jpeg'},
        {'name': 'Mushroom Matar + 2 Roti', 'cal': 350, 'prot': 12, 'carbs': 45, 'fats': 12, 'type': 'Veg', 'img': 'https://media.istockphoto.com/id/1471675258/photo/spicy-button-mushroom-curry-cooked-with-green-peas.jpg?s=2048x2048&w=is&k=20&c=Ys5A6kA5VBfPbXbDBdUDsSxKumB87gGQ3eNaxZbunaY='},
        {'name': 'Lemon Chicken (Dry)', 'cal': 300, 'prot': 35, 'carbs': 5, 'fats': 12, 'type': 'Non-Veg', 'img': 'https://images.pexels.com/photos/35071816/pexels-photo-35071816.jpeg'},
        {'name': 'Moong Dal Soup + Toast', 'cal': 250, 'prot': 14, 'carbs': 35, 'fats': 5, 'type': 'Veg', 'img': 'https://www.indianhealthyrecipes.com/wp-content/uploads/2021/06/moong-dal-soup.jpg'},
        {'name': 'Kadhai Paneer (Less Oil)', 'cal': 400, 'prot': 18, 'carbs': 15, 'fats': 25, 'type': 'Veg', 'img': 'https://www.indianhealthyrecipes.com/wp-content/uploads/2022/04/kadai-paneer-recipe.jpg'},
        {'name': 'Tandoori Chicken + Mint Chutney', 'cal': 350, 'prot': 40, 'carbs': 5, 'fats': 15, 'type': 'Non-Veg', 'img': 'https://images.unsplash.com/photo-1599487488170-d11ec9c172f0?auto=format&fit=crop&q=80&w=400'},
        {'name': 'Mix Veg Curry + 2 Roti', 'cal': 320, 'prot': 8, 'carbs': 45, 'fats': 10, 'type': 'Veg', 'img': 'https://images.pexels.com/photos/10695966/pexels-photo-10695966.jpeg'}
    ]
}

def calculate_bmr(user):
    if user.gender == 'Male':
        bmr = (10 * user.weight) + (6.25 * user.height) - (5 * user.age) + 5
    else:
        bmr = (10 * user.weight) + (6.25 * user.height) - (5 * user.age) - 161
    
    factors = {'Sedentary': 1.2, 'Lightly Active': 1.375, 'Moderately Active': 1.55, 'Very Active': 1.725}
    tdee = bmr * factors.get(user.activity_level, 1.2)
    
    # Adjust Target based on Goal
    if user.goal == 'Weight Loss': return int(tdee - 500)
    elif user.goal == 'Muscle Gain': return int(tdee + 400)
    else: return int(tdee)

def generate_plan(user, target_cal):
    plan = {'breakfast': {}, 'lunch': {}, 'snack': {}, 'dinner': {}, 'totals': {'cal':0, 'prot':0, 'carbs':0, 'fats':0}}
    
    def get_meal(category):
        options = FOOD_DB[category]
        
        # 1. Filter by Veg/Non-Veg
        if user.preference == 'Veg':
            options = [x for x in options if x['type'] == 'Veg']
            
        # 2. Filter by GOAL (The Logic Upgrade)
        if user.goal == 'Weight Loss':
            # Only pick lighter meals (cal < 500)
            smart_options = [x for x in options if x['cal'] < 500]
        elif user.goal == 'Muscle Gain':
            # Only pick heavier meals (cal > 300)
            smart_options = [x for x in options if x['cal'] > 300]
        else:
            smart_options = options

        # Safety: If filtering removed everything, revert to all options
        if not smart_options: smart_options = options
            
        return random.choice(smart_options)

    for meal in ['breakfast', 'lunch', 'snack', 'dinner']:
        selected = get_meal(meal)
        plan[meal] = selected
        
        plan['totals']['cal'] += selected['cal']
        plan['totals']['prot'] += selected['prot']
        plan['totals']['carbs'] += selected['carbs']
        plan['totals']['fats'] += selected['fats']
    
    return plan