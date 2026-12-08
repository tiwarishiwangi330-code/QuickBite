from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Restaurant, Dish, Order, Feedback

FOOD_IMAGES = [
    "https://images.unsplash.com/photo-1585937421612-70a008356fbe?w=600&q=80",
    "https://images.unsplash.com/photo-1631452180519-c014fe946bc7?w=600&q=80",
    "https://images.unsplash.com/photo-1565557623262-b51c2513a641?w=600&q=80",
    "https://images.unsplash.com/photo-1601050690597-df0568f70950?w=600&q=80",
    "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=600&q=80",
    "https://images.unsplash.com/photo-1574071318508-1cdbab80d002?w=600&q=80",
    "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=600&q=80",
    "https://images.unsplash.com/photo-1550547660-d9450f859349?w=600&q=80",
    "https://images.unsplash.com/photo-1544025162-d76694265947?w=600&q=80",
    "https://images.unsplash.com/photo-1626700051175-6818013e1d4f?w=600&q=80",
    "https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=600&q=80",
    "https://images.unsplash.com/photo-1555939594-58d7cb561ad1?w=600&q=80",
    "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=600&q=80",
    "https://images.unsplash.com/photo-1567620905732-2d1ec7ab7445?w=600&q=80",
    "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?w=600&q=80",
    "https://images.unsplash.com/photo-1482049016688-2d3e1b311543?w=600&q=80",
    "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=600&q=80",
    "https://images.unsplash.com/photo-1473093295043-cdd812d0e601?w=600&q=80",
    "https://images.unsplash.com/photo-1551024601-bec78aea704b?w=600&q=80",
    "https://images.unsplash.com/photo-1563805042-7684c019e1cb?w=600&q=80",
]

# 10 real-style restaurants & food stalls with 20 dishes each
STARTER_PLACES = [
    ("Haldiram's Kitchen", "North Indian & Snacks", False, 4.7, "25 mins", FOOD_IMAGES[0], [
        ("Paneer Tikka Masala", "Main Course", 270), ("Dal Makhani", "Main Course", 230),
        ("Chole Bhature", "Combos", 165), ("Rajma Chawal Bowl", "Combos", 155),
        ("Butter Naan", "Breads", 55), ("Garlic Naan", "Breads", 65),
        ("Aloo Paratha", "Breads", 85), ("Paneer Paratha", "Breads", 105),
        ("Veg Biryani", "Rice", 240), ("Jeera Pulao", "Rice", 150),
        ("Dahi Bhalla", "Snacks", 110), ("Samosa Chaat", "Snacks", 95),
        ("Kachori Sabzi", "Snacks", 90), ("Paneer Pakora", "Snacks", 140),
        ("Boondi Raita", "Sides", 75), ("Mango Lassi", "Beverages", 100),
        ("Masala Chai", "Beverages", 45), ("Gulab Jamun", "Desserts", 95),
        ("Rasmalai", "Desserts", 125), ("Kaju Katli Box (250g)", "Desserts", 260),
    ]),
    ("Sagar Gaire", "Fast Food & Indian Fusion", False, 4.6, "22 mins", FOOD_IMAGES[6], [
        ("Paneer Sandwich", "Sandwiches", 120), ("Cheese Chilli Sandwich", "Sandwiches", 140),
        ("Veg Grill Sandwich", "Sandwiches", 110), ("Club Paneer Sandwich", "Sandwiches", 165),
        ("Pav Bhaji", "Street Classics", 150), ("Cheese Pav Bhaji", "Street Classics", 180),
        ("Chole Kulche", "Street Classics", 130), ("Paneer Kulche", "Street Classics", 155),
        ("Hakka Noodles", "Indo-Chinese", 170), ("Veg Manchurian Gravy", "Indo-Chinese", 185),
        ("Chilli Paneer Dry", "Indo-Chinese", 210), ("Fried Rice", "Indo-Chinese", 160),
        ("Crispy Corn", "Starters", 165), ("French Fries", "Starters", 100),
        ("Peri Peri Fries", "Starters", 120), ("Cold Coffee", "Beverages", 95),
        ("Chocolate Shake", "Beverages", 120), ("Mint Mojito", "Beverages", 85),
        ("Brownie with Ice Cream", "Desserts", 150), ("Vanilla Sundae", "Desserts", 110),
    ]),
    ("La Pino'z Pizza", "Pizzas, Pastas & Garlic Bread", False, 4.5, "30 mins", FOOD_IMAGES[4], [
        ("Margherita Pizza", "Pizza", 249), ("Farm Villa Pizza", "Pizza", 329),
        ("Cheesy 7 Pizza", "Pizza", 399), ("Paneer Makhani Pizza", "Pizza", 359),
        ("Garden Special Pizza", "Pizza", 339), ("Spiced Paneer Pizza", "Pizza", 349),
        ("Jalapeno Paprika Pizza", "Pizza", 299), ("Classic Corn Pizza", "Pizza", 259),
        ("Red Sauce Penne Pasta", "Pasta", 229), ("White Sauce Alfredo Pasta", "Pasta", 249),
        ("Pink Sauce Pasta", "Pasta", 259), ("Baked Mac & Cheese", "Pasta", 269),
        ("Garlic Breadsticks", "Sides", 129), ("Stuffed Garlic Bread", "Sides", 169),
        ("Taco Mexicana Veg", "Sides", 149), ("Potato Wedges", "Sides", 119),
        ("Peach Iced Tea", "Beverages", 89), ("Lemonade Fizz", "Beverages", 79),
        ("Choco Lava Cake", "Desserts", 109), ("Blueberry Cheesecake Jar", "Desserts", 159),
    ]),
    ("Behrouz Biryani", "Royal Dum Biryani", False, 4.7, "35 mins", FOOD_IMAGES[10], [
        ("Subz Dum Biryani", "Biryani", 299), ("Paneer Subz Dum Biryani", "Biryani", 339),
        ("Jackfruit Kathal Biryani", "Biryani", 329), ("Murgh Dum Biryani", "Biryani", 369),
        ("Smoked Chicken Dum Biryani", "Biryani", 389), ("Mutton Dum Biryani", "Biryani", 449),
        ("Egg Dum Biryani", "Biryani", 289), ("Lucknowi Subz Biryani", "Biryani", 319),
        ("Zafrani Paneer Tikka", "Kebabs", 259), ("Dahi Kebab", "Kebabs", 219),
        ("Galouti Kebab", "Kebabs", 279), ("Crispy Falafel Bites", "Kebabs", 199),
        ("Burani Raita", "Accompaniments", 79), ("Mirchi Ka Salan", "Accompaniments", 99),
        ("Warqi Paratha", "Breads", 75), ("Rose Falooda", "Beverages", 139),
        ("Thandai Cooler", "Beverages", 129), ("Shahi Tukda", "Desserts", 149),
        ("Moong Dal Halwa", "Desserts", 139), ("Dates & Almond Ladoo", "Desserts", 159),
    ]),
    ("Burger King", "Burgers, Wraps & Fries", False, 4.4, "25 mins", FOOD_IMAGES[7], [
        ("Crispy Veg Burger", "Burgers", 99), ("Veg Whopper", "Burgers", 199),
        ("Paneer Royale Burger", "Burgers", 219), ("Chicken Whopper", "Burgers", 229),
        ("Fiery Chicken Burger", "Burgers", 189), ("Double Cheese Burger", "Burgers", 179),
        ("BK Classic Veg", "Burgers", 119), ("Crispy Paneer Wrap", "Wraps", 169),
        ("Chicken Makhani Wrap", "Wraps", 189), ("Medium Fries", "Sides", 109),
        ("Large Fries", "Sides", 139), ("Cheesy Fries", "Sides", 149),
        ("Veggie Strips (6 pcs)", "Sides", 129), ("Chicken Wings (4 pcs)", "Sides", 179),
        ("Hash Brown", "Sides", 69), ("Pepsi Zero Sugar", "Beverages", 79),
        ("Mango Thick Shake", "Beverages", 149), ("Berry Blast Shake", "Beverages", 149),
        ("Chocolate Sundae", "Desserts", 89), ("Soft Serve Cone", "Desserts", 49),
    ]),
    ("Wow! Momo", "Momos, Bao & Thukpa", False, 4.5, "28 mins", FOOD_IMAGES[11], [
        ("Steamed Veg Momos (5 pcs)", "Momos", 129), ("Pan Fried Veg Momos (5 pcs)", "Momos", 149),
        ("Darjeeling Steamed Veg Momos", "Momos", 139), ("Cheese Corn Momos", "Momos", 169),
        ("Steamed Chicken Momos (5 pcs)", "Momos", 149), ("Pan Fried Chicken Momos", "Momos", 169),
        ("Chilli Chicken Momos", "Momos", 189), ("Tandoori Paneer Momos", "Momos", 179),
        ("Veg Chilli Bao", "Bao", 159), ("Chicken Teriyaki Bao", "Bao", 179),
        ("Veg Thukpa Soup Bowl", "Bowls", 179), ("Chicken Thukpa Soup Bowl", "Bowls", 199),
        ("Schezwan Momo Rice Bowl", "Bowls", 219), ("Crispy Chilli Potato", "Starters", 159),
        ("Golden Corn Salt & Pepper", "Starters", 149), ("Spring Rolls", "Starters", 139),
        ("Himalayan Pink Lime Soda", "Beverages", 89), ("Iced Peach Tea", "Beverages", 99),
        ("Chocolate Momo Dessert", "Desserts", 139), ("Caramel Custard Cup", "Desserts", 119),
    ]),
    ("Bapu Ki Kutia", "Traditional Indian Thali & Curries", False, 4.6, "30 mins", FOOD_IMAGES[1], [
        ("Classic Veg Thali", "Thalis", 220), ("Maharaja Deluxe Thali", "Thalis", 310),
        ("Palak Paneer", "Main Course", 230), ("Paneer Bhurji", "Main Course", 250),
        ("Dal Tadka", "Main Course", 170), ("Baingan Bharta", "Main Course", 190),
        ("Bhindi Masala", "Main Course", 180), ("Mix Veg Sabzi", "Main Course", 185),
        ("Tawa Roti (2 pcs)", "Breads", 40), ("Missi Roti", "Breads", 60),
        ("Lachha Paratha", "Breads", 70), ("Poha Jalebi Combo", "Breakfast", 110),
        ("Sabudana Khichdi", "Breakfast", 120), ("Upma Bowl", "Breakfast", 105),
        ("Curd Bowl", "Sides", 65), ("Papad Basket", "Sides", 45),
        ("Buttermilk / Chaas", "Beverages", 60), ("Badam Milk", "Beverages", 95),
        ("Jalebi Rabri", "Desserts", 130), ("Besan Laddu (2 pcs)", "Desserts", 85),
    ]),
    ("Chatori Gali Chaat Stall", "Street Chaat & Golgappe", True, 4.8, "18 mins", FOOD_IMAGES[3], [
        ("Suji Golgappe (8 pcs)", "Stalls", 60), ("Atta Golgappe (8 pcs)", "Stalls", 50),
        ("Dahi Puri", "Stalls", 85), ("Sev Puri", "Stalls", 80),
        ("Aloo Tikki Chaat", "Stalls", 90), ("Palak Patta Chaat", "Stalls", 110),
        ("Papdi Chaat", "Stalls", 85), ("Basket Chaat", "Stalls", 120),
        ("Ram Laddoo", "Stalls", 95), ("Bhutte Ka Kees", "Stalls", 80),
        ("Indori Poha Bowl", "Stalls", 65), ("Khaman Dhokla Plate", "Stalls", 75),
        ("Mirchi Vada", "Stalls", 60), ("Bread Pakora", "Stalls", 55),
        ("Masala Peanuts Cup", "Stalls", 50), ("Kalanji / Sweet Paan", "Stalls", 40),
        ("Nimbu Shikanji", "Beverages", 55), ("Jaljeera Cooler", "Beverages", 50),
        ("Kulfi Falooda", "Desserts", 100), ("Malpua (2 pcs)", "Desserts", 90),
    ]),
    ("Nukkad Roll & Shawarma Stall", "Street Rolls, Wraps & Grills", True, 4.7, "20 mins", FOOD_IMAGES[9], [
        ("Double Egg Roll", "Stalls", 95), ("Egg Chicken Roll", "Stalls", 130),
        ("Paneer Kathi Roll", "Stalls", 120), ("Cheese Corn Roll", "Stalls", 115),
        ("Soya Chaap Roll", "Stalls", 125), ("Malai Chaap Tikka Roll", "Stalls", 145),
        ("Veg Shawarma Roll", "Stalls", 135), ("Chicken Shawarma Roll", "Stalls", 160),
        ("Crispy Potato Roll", "Stalls", 85), ("Schezwan Noodle Roll", "Stalls", 100),
        ("Afghani Soya Chaap", "Stalls", 180), ("Tandoori Soya Chaap", "Stalls", 175),
        ("Masala Maggi", "Stalls", 70), ("Cheese Corn Maggi", "Stalls", 95),
        ("Veg Momos Stall Plate (8 pcs)", "Stalls", 110), ("Fried Momos Stall Plate", "Stalls", 125),
        ("Green Chutney & Mayo Dip", "Sides", 25), ("Banta Soda / Kala Khatta", "Beverages", 60),
        ("Cold Bournvita", "Beverages", 85), ("Choco Roll Dessert", "Desserts", 95),
    ]),
    ("Tapri Chai & Bun Maska Stall", "Chai, Bun Maska & Evening Bites", True, 4.9, "15 mins", FOOD_IMAGES[14], [
        ("Adrak Cutting Chai", "Stalls", 35), ("Elaichi Chai", "Stalls", 40),
        ("Masala Gur Chai", "Stalls", 45), ("Irani Chai", "Stalls", 50),
        ("Classic Bun Maska", "Stalls", 55), ("Jam Bun Maska", "Stalls", 65),
        ("Cheese Bun", "Stalls", 80), ("Masala Toast Sandwich", "Stalls", 90),
        ("Cheese Chilli Toast", "Stalls", 110), ("Veg Puff / Patties", "Stalls", 45),
        ("Paneer Puff", "Stalls", 60), ("Egg Puff", "Stalls", 55),
        ("Khari Biscuits Pack", "Stalls", 50), ("Butter Osmania Biscuits", "Stalls", 60),
        ("Salted Roasted Peanuts", "Stalls", 40), ("Banana Walnut Cake Slice", "Stalls", 75),
        ("Hot Chocolate Cup", "Beverages", 90), ("Ginger Lemon Honey Tea", "Beverages", 55),
        ("Shahi Kulfi Stick", "Desserts", 65), ("Cream Roll", "Desserts", 45),
    ]),
]

def ensure_places_loaded():
    # Populate all 10 restaurants & stalls (200 dishes total) if not yet seeded in DB
    if Restaurant.objects.count() >= 10:
        return
    for name, cuisine, is_stall, rating, d_time, img, dishes in STARTER_PLACES:
        rest, created = Restaurant.objects.get_or_create(
            name=name,
            defaults={
                "cuisine": cuisine,
                "is_stall": is_stall,
                "rating": rating,
                "delivery_time": d_time,
                "image_url": img,
            },
        )
        if created or rest.dishes.count() < 20:
            rest.dishes.all().delete()
            Dish.objects.bulk_create([
                Dish(
                    restaurant=rest,
                    name=d_name,
                    category=cat,
                    price=price,
                    image_url=FOOD_IMAGES[idx % len(FOOD_IMAGES)],
                )
                for idx, (d_name, cat, price) in enumerate(dishes)
            ])

def landing(request):
    ensure_places_loaded()
    restaurants = Restaurant.objects.all()[:3]
    stalls = Restaurant.objects.filter(is_stall=True)[:3]
    feedbacks = Feedback.objects.order_by('-created_at')[:3]
    return render(request, 'landing.html', {
        'restaurants': restaurants,
        'stalls': stalls,
        'feedbacks': feedbacks,
    })

def register_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        if not User.objects.filter(username=username).exists():
            user = User.objects.create_user(username=username, email=email, password=password)
            login(request, user)
            return redirect('services')
    return render(request, 'register.html')

def login_view(request):
    if request.method == 'POST':
        user = authenticate(request, username=request.POST['username'], password=request.POST['password'])
        if user:
            login(request, user)
            return redirect('services')
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('landing')

def services(request):
    ensure_places_loaded()
    qs = Restaurant.objects.all()
    q = request.GET.get('q', '').strip()
    place_type = request.GET.get('type', 'all')
    sort = request.GET.get('sort', '')

    if place_type == 'stall':
        qs = qs.filter(is_stall=True)
    elif place_type == 'restaurant':
        qs = qs.filter(is_stall=False)

    if q:
        qs = qs.filter(name__icontains=q) | qs.filter(cuisine__icontains=q)

    if sort == 'az':
        qs = qs.order_by('name')
    elif sort == 'za':
        qs = qs.order_by('-name')
    elif sort == 'latest':
        qs = qs.order_by('-created_at')

    return render(request, 'services.html', {
        'restaurants': qs,
        'count': qs.count(),
        'q': q,
        'place_type': place_type,
        'sort': sort,
    })

def restaurant_menu(request, rest_id):
    restaurant = get_object_or_404(Restaurant, id=rest_id)
    dishes = restaurant.dishes.all()
    cat = request.GET.get('cat', '')
    if cat:
        dishes = dishes.filter(category__iexact=cat)
    categories = restaurant.dishes.values_list('category', flat=True).distinct()
    return render(request, 'menu.html', {
        'restaurant': restaurant,
        'dishes': dishes,
        'categories': categories,
    })

def update_cart(request, dish_id, action):
    cart = request.session.get('cart', {})
    key = str(dish_id)
    if action == 'add':
        cart[key] = cart.get(key, 0) + 1
    elif action == 'sub' and key in cart:
        cart[key] -= 1
        if cart[key] <= 0:
            del cart[key]
    elif action == 'remove' and key in cart:
        del cart[key]
    request.session['cart'] = cart
    return redirect(request.META.get('HTTP_REFERER', 'cart'))

def cart_view(request):
    cart = request.session.get('cart', {})
    items, total = [], 0
    for dish_id, qty in cart.items():
        dish = get_object_or_404(Dish, id=int(dish_id))
        subtotal = dish.price * qty
        total += subtotal
        items.append({'dish': dish, 'qty': qty, 'subtotal': subtotal})
    return render(request, 'cart.html', {'items': items, 'total': total})

@login_required
def payment_view(request):
    cart = request.session.get('cart', {})
    if not cart:
        return redirect('services')
    items_list, total = [], 0
    for dish_id, qty in cart.items():
        dish = get_object_or_404(Dish, id=int(dish_id))
        total += dish.price * qty
        items_list.append(f"{dish.name} x{qty}")
    if request.method == 'POST':
        order = Order.objects.create(
            user=request.user,
            items_summary=", ".join(items_list),
            total_amount=total,
            payment_method=request.POST['payment_method'],
            address=request.POST['address'],
        )
        request.session['cart'] = {}
        return redirect('invoice', order_id=order.id)
    return render(request, 'payment.html', {'total': total})

@login_required
def invoice_view(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'invoice.html', {'order': order})

def feedback_view(request):
    submitted = False
    if request.method == 'POST':
        Feedback.objects.create(
            name=request.POST['name'],
            email=request.POST['email'],
            rating=request.POST['rating'],
            message=request.POST['message'],
        )
        submitted = True
    feedbacks = Feedback.objects.order_by('-created_at')
    return render(request, 'feedback.html', {'submitted': submitted, 'feedbacks': feedbacks})