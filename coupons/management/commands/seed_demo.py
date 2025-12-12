from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from coupons.models import Coupon
from django.utils import timezone
from datetime import timedelta

User = get_user_model()

class Command(BaseCommand):
    help = "Create demo user and sample coupons"

    def handle(self, *args, **options):
        u, created = User.objects.get_or_create(
            email="hire-me@anshumat.org",
            defaults={"username": "hireme", "is_active": True}
        )
        if created:
            u.set_password("HireMe@2025!")
            u.save()
            self.stdout.write(self.style.SUCCESS("Created demo user hire-me@anshumat.org"))
        else:
            self.stdout.write("Demo user already exists")

        # create one or two sample coupons
        now = timezone.now()
        def create_coupon(code, desc, dtype, val, days=30, maxAmt=None, eligibility=None):
            start = now - timedelta(days=1)
            end = now + timedelta(days=days)
            Coupon.objects.update_or_create(
                code=code,
                defaults={
                    "description": desc,
                    "discountType": dtype,
                    "discountValue": val,
                    "maxDiscountAmount": maxAmt,
                    "startDate": start,
                    "endDate": end,
                    "eligibility": eligibility or {}
                }
            )
            self.stdout.write(self.style.SUCCESS(f"Seeded {code}"))

        create_coupon("WELCOME100", "Flat 100 off new users", "FLAT", 100,
                      eligibility={"allowedUserTiers": ["NEW"], "firstOrderOnly": True})
        create_coupon("PERC10", "10% off upto 200", "PERCENT", 10, maxAmt=200,
                      eligibility={"minCartValue": 500})
        self.stdout.write(self.style.SUCCESS("Seeding complete"))
