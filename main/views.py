from django.shortcuts import render,redirect
from .models import *
from django.contrib import auth
from .forms import CategoryForm
from .forms import productForm
from django.contrib.auth.decorators import login_required,user_passes_test
from django.shortcuts import get_object_or_404
from django.views.decorators.http import require_POST as POST_required
from django.db.models import Sum
from datetime import datetime



from .models import OrderItem, Feedback  # assuming OrderItem has product, quantity, and order with date

# Create your views here.

def home(request):
    categories = Category.objects.all()[:4]  # Fetch first 4 categories for display
    featured_products = Product.objects.all()[:4]  # Fetch first 4 products as featured
    return render(request, 'home.html', {'categories': categories, 'featured_products': featured_products})

def login(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = auth.authenticate(request, username=email, password=password)
        if user:
            auth.login(request,user)
            return redirect('home')  # Redirect to home page after successful login
        else:
            return render(request, 'login.html', {'error': 'Invalid email or password.'})
    return render(request, 'login.html')    


def register(request):
    if request.method =='POST':
        # Process registration data here
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        phone_no = request.POST.get('phone_no')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        if not (first_name and last_name and email and phone_no and password and confirm_password):
            return render(request, 'register.html', {'error': 'All fields are required.'})
        elif password != confirm_password:
            return render(request, 'register.html', {'error': 'Passwords do not match.'})
        elif Register.objects.filter(email=email).exists():
            return render(request, 'register.html', {'error': 'Email already registered.'})
        elif phone_no and (not phone_no.isdigit() or len(phone_no) != 10):
            return render(request, 'register.html', {'error': 'Invalid phone number.'})
        else:
        
            # Create user instance
            user = Register.objects.create_user(
                username=email,
                email=email,
                first_name=first_name,
                last_name=last_name,
                phone_no=phone_no,
                password=password
            )
            return redirect('login')  # Redirect to login page after successful registration
    return render(request, 'register.html')    


def logout(request):
    auth.logout(request)
    return redirect('login')  # Redirect to login page after logout


def superuser_required(view_func):
    decorated_view_func = user_passes_test(lambda u: u.is_superuser, login_url='login')(view_func)
    return decorated_view_func  

def categories_view(request):
    categories = Category.objects.all()
    return render(request, 'categories.html', {'categories': categories})

@superuser_required
def add_category_view(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('categories')
    else:
        form = CategoryForm()
    return render(request, 'addcategory.html', {'form': form})



@superuser_required
def add_product_view(request,category_id):
    category = Category.objects.get(id=category_id)
    if request.method == 'POST':
        form = productForm(request.POST,request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.category = category
            product.save()
            return redirect('category_products', category_id=category.id)    
    else:
        form=productForm()
    return render(request,'add_product.html',{'form':form,'category_id':category.id})       

@superuser_required
def edit_category_view(request, category_id):
    category = Category.objects.get(id=category_id)
    if request.method == 'POST':
        form = CategoryForm(request.POST, request.FILES, instance=category)
        if form.is_valid():
            form.save()
            return redirect('categories')
    else:
        form = CategoryForm(instance=category)
    return render(request, 'addcategory.html', {'form': form, 'category': category})

@superuser_required
def delete_category_view(request, category_id):
    category = Category.objects.get(id=category_id)
    category.delete()
    return redirect('categories')

def category_products_view(request, category_id):
    category = Category.objects.get(id=category_id)
    products = Product.objects.filter(category=category)
    return render(request, 'product_category.html', {'category': category, 'products': products})

def all_products_view(request):
    products = Product.objects.all()
    return render(request, 'all_products.html', {'products': products})
    
def product_detail_view(request, product_id):
    product = Product.objects.get(id=product_id)
    return render(request, 'product_detail.html', {'product': product}) 


def add_to_cart(request,product_id):
    product=Product.objects.get(id=product_id) 
    user=request.user
    if Cart.objects.filter(product=product,user=user).exists():
        cart_item=Cart.objects.get(product=product,user=user)
        cart_item.quantity += 1
        cart_item.save()
    else:
        Cart.objects.create(product=product,user=user,quantity=1)
    return redirect('cart_view')

def cart_view(request):
    cart_items=Cart.objects.filter(user=request.user)
    total = sum(item.total_price() for item in cart_items)
    return render(request,'cart_view.html',{'cart_items':cart_items, 'total': total})


def increase_quantity(request,cart_item_id):
    cart_item=Cart.objects.get(id=cart_item_id)
    cart_item.quantity += 1
    cart_item.save()
    return redirect('cart_view')

def decrease_quantity(request,cart_item_id):
    cart_item=Cart.objects.get(id=cart_item_id)
    if cart_item.quantity > 1:
        cart_item.quantity -= 1
        cart_item.save()
    else:
        cart_item.delete()
    return redirect('cart_view')



@login_required
def place_order(request):
    cart_items = Cart.objects.filter(user=request.user)

    if not cart_items.exists():
        return redirect('cart')

    total_quantity = sum(item.quantity for item in cart_items)
    total_price = sum(item.product.price * item.quantity for item in cart_items)

    if request.method == 'POST':
        address = request.POST['address']
        payment_method = request.POST['payment_method']

        if payment_method == 'COD':
            payment_status = 'Pending'
        else:
            payment_status = 'Completed'

        # 1️⃣ Create Order
        order = Order.objects.create(
            user=request.user,
            total_quantity=total_quantity,
            total_price=total_price,
            delivery_address=address,
            payment_method=payment_method,
            payment_status=payment_status,
            order_status="pending"

        )

        # 2️⃣ Create Order Items
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price * item.quantity
            )

        # 3️⃣ Clear Cart
        cart_items.delete()

        return redirect('order_success', order_id=order.id)

    return render(request, 'check_out.html', {
        'cart_items': cart_items,
        'total_price': total_price
    })


@login_required
def order_success(request, order_id):
    order = Order.objects.get(id=order_id, user=request.user)
    order_items = OrderItem.objects.filter(order=order)
    print(order_items)
    return render(request, 'order_success.html', {'order': order, 'order_items': order_items})      
    

def order_history(request):
    orders = Order.objects.filter(user=request.user).order_by('-ordered_at')
    return render(request, 'order_history.html', {'orders': orders})


@superuser_required
def admin_order_history(request):
    orders = Order.objects.all().order_by('-ordered_at')
    user=request.user
    return render(request, 'order_history.html', {'orders': orders})

@superuser_required
@POST_required
def update_order_status(request, order_id):
    # Get the order object
    order = get_object_or_404(Order, id=order_id)
    new_status = request.POST.get("status")
    if new_status in ['Pending', 'Confirmed', 'Shipped', 'Delivered', 'Cancelled']:
        order.order_status = new_status
        order.save()
        return redirect('admin_order_history') 
    else:
        return redirect('admin_order_history')   
    


@login_required
def add_feedback(request, order_id):
    order = Order.objects.get(id=order_id, user=request.user)
    if request.method == 'POST':
        feedback_text = request.POST.get('comments')
        # Save feedback to your model (you need a Feedback model)
        Feedback.objects.create(order=order, user=request.user, comments=feedback_text)
        return redirect('order_history')
    return render(request, 'add_feedback.html', {'order': order})

@superuser_required
def feedback_list(request):# Redirect to home on POST request
    feedbacks = Feedback.objects.all().order_by('-submitted_at')
    return render(request, 'feedback.html', {'feedbacks': feedbacks})
    user=request.user    


def mens_watches(request):
    mens_products = Product.objects.filter(gender='Male')
    return render(request, 'mens_watches.html', {'products': mens_products})   

def womens_watches(request):
    womens_products = Product.objects.filter(gender='Female')           
    return render(request, 'womens_watches.html', {'products': womens_products})
    

def user_views(request):
    users = Register.objects.filter(is_superuser=False)
    return render(request, 'user_views.html', {'users': users})

def user_order_history(request, user_id):
    user = get_object_or_404(Register, id=user_id)
    orders = Order.objects.filter(user=user).order_by('-ordered_at')
    return render(request, 'order_history.html', {'orders': orders, 'viewed_user': user})


def monthly_report(request):
    now = datetime.now()
    month = request.GET.get('month', now.month)
    year = request.GET.get('year', now.year)
    
    # Convert to int
    month = int(month)
    year = int(year)

    # Filter orders for selected month
    sales = OrderItem.objects.filter(order__ordered_at__year=year, order__ordered_at__month=month)

    # Total products sold
    total_products_sold = sales.aggregate(total=Sum('quantity'))['total'] or 0

    # Total revenue
    total_revenue = sales.aggregate(total=Sum('price'))['total'] or 0

    # Prepare list of sales per product
    monthly_sales = sales.values('product__name', 'product_id').annotate(
        quantity=Sum('quantity'),
        total_amount=Sum('price')
    )

    context = {
        'total_products_sold': total_products_sold,
        'total_revenue': total_revenue,
        'monthly_sales': monthly_sales,
        'selected_month': month,
        'selected_year': year
    }
    return render(request, 'monthly_report.html', context)      