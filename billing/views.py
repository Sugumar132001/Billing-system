from django.shortcuts import render, redirect, get_object_or_404
from django.core.mail import send_mail
from django.db import transaction
from django.contrib import messages
from .models import Product, Purchase, PurchaseItem


def create_bill(request):
    products = Product.objects.all()

    if request.method == 'POST':
        email = request.POST.get('customer_email')
        paid_amount = float(request.POST.get('paid_amount') or 0)
        product_ids = request.POST.getlist('product_id')
        quantities = request.POST.getlist('quantity')

        with transaction.atomic():
            purchase = Purchase.objects.create(customer_email=email, paid_amount=paid_amount)
            total = 0
            added_items = 0

            for pid, qty in zip(product_ids, quantities):
                pid = pid.strip()
                if not pid:
                    continue

                try:
                    # case-insensitive lookup (p001 == P001)
                    product = Product.objects.get(product_id__iexact=pid)
                except Product.DoesNotExist:
                    print(f"[WARN] Product not found for ID: {pid}")
                    continue

                try:
                    qty = int(qty)
                except ValueError:
                    qty = 1

                if qty <= 0:
                    continue

                # Calculate price with tax
                price_with_tax = (product.price * qty) * (1 + product.tax_percentage / 100)
                PurchaseItem.objects.create(
                    purchase=purchase,
                    product=product,
                    quantity=qty,
                    price_with_tax=price_with_tax
                )

                total += price_with_tax
                added_items += 1

                # Decrease stock
                product.available_stocks = max(product.available_stocks - qty, 0)
                product.save()

            purchase.total_amount = total
            purchase.balance_amount = paid_amount - total
            purchase.save()

        if added_items == 0:
            messages.warning(request, "⚠️ No valid products were added. Please check product IDs.")
        else:
            messages.success(request, f"✅ Bill created successfully for {email}!")

        # Send email (prints to console)
        send_mail(
            subject='Your Bill Summary',
            message=f'Total: ₹{total:.2f}\nPaid: ₹{paid_amount:.2f}\nBalance: ₹{purchase.balance_amount:.2f}',
            from_email="sugumar200113@gmail.com",
            recipient_list=[email],
        )

        return redirect('bill_summary', pk=purchase.id)

    return render(request, 'billing/bill_form.html', {'products': products})


def bill_summary(request, pk):
    purchase = get_object_or_404(Purchase, pk=pk)
    return render(request, 'billing/bill_summary.html', {'purchase': purchase})


def purchase_list(request):
    email = request.GET.get('email')
    purchases = Purchase.objects.filter(customer_email__iexact=email) if email else []
    return render(request, 'billing/purchase_list.html', {'purchases': purchases})
