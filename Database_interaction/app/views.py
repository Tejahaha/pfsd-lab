from django.shortcuts import render,redirect,get_object_or_404
from .models import Product

def seed():
    if not Product.objects.exists():
        for n,p,d in [("Python Book",499,"Learn Python"),("USB Hub",799,"4-port USB"),("Notebook",149,"A5 ruled"),("Pen Drive 32GB",399,"USB 3.0")]:
            Product.objects.create(name=n,price=p,description=d)

def shop(request):
    seed()
    return render(request,'shop.html',{'products':Product.objects.all(),'cart_count':len(request.session.get('cart',{}))})

def add_to_cart(request,pk):
    cart=request.session.get('cart',{})
    cart[str(pk)]=cart.get(str(pk),0)+1
    request.session['cart']=cart
    return redirect('shop')

def remove_from_cart(request,pk):
    cart=request.session.get('cart',{})
    cart.pop(str(pk),None)
    request.session['cart']=cart
    return redirect('cart')

def cart(request):
    cart=request.session.get('cart',{})
    items=[]
    total=0
    for pid,qty in cart.items():
        p=Product.objects.filter(pk=pid).first()
        if p:
            items.append({'product':p,'qty':qty,'subtotal':p.price*qty})
            total+=p.price*qty
    return render(request,'cart.html',{'items':items,'total':total})

def checkout(request):
    request.session['cart']={}
    return render(request,'checkout.html')
