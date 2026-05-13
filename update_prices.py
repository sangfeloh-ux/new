import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'airtel_project.settings')
django.setup()

from withdraw.models import StarlinkPackage

# Define the target prices for Niger (XOF - Franc CFA)
# Offers: 750, 1500, 3000, 5500, 12000, 20000 XOF
price_updates = [
    {
        "name": "Forfait Starter / Starter Plan",
        "price": 750.00,
        "data_limit": "5 GB",
        "description": "Forfait de démarrage idéal pour un usage léger. / Starter plan ideal for light usage."
    },
    {
        "name": "Forfait Basic / Basic Plan",
        "price": 1500.00,
        "data_limit": "15 GB",
        "description": "Forfait basique pour la navigation quotidienne. / Basic plan for everyday browsing."
    },
    {
        "name": "Forfait Standard / Standard Plan",
        "price": 3000.00,
        "data_limit": "30 GB",
        "description": "Forfait standard pour les familles et le streaming. / Standard plan for families and streaming."
    },
    {
        "name": "Forfait Premium / Premium Plan",
        "price": 5500.00,
        "data_limit": "60 GB",
        "description": "Forfait premium pour une utilisation intensive. / Premium plan for heavy usage."
    },
    {
        "name": "Forfait Business / Business Plan",
        "price": 12000.00,
        "data_limit": "150 GB",
        "description": "Forfait professionnel pour les entreprises. / Professional plan for businesses."
    },
    {
        "name": "Forfait Illimité / Unlimited Plan",
        "price": 20000.00,
        "data_limit": "Illimité / Unlimited",
        "description": "Accès illimité à internet haut débit Starlink. / Unlimited access to Starlink high-speed internet."
    },
]

# First, deactivate all existing packages
StarlinkPackage.objects.all().update(is_active=False)

for pkg in price_updates:
    package, created = StarlinkPackage.objects.update_or_create(
        name=pkg["name"],
        defaults={
            'price': pkg["price"],
            'data_limit': pkg["data_limit"],
            'description': pkg["description"],
            'is_active': True
        }
    )
    if created:
        print(f"Created: {pkg['name']} - XOF {pkg['price']}")
    else:
        print(f"Updated: {pkg['name']} - XOF {pkg['price']}")

print("\nAll Niger packages updated successfully.")
print("Offers: 750, 1500, 3000, 5500, 12000, 20000 XOF")
