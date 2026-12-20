from allauth.core.exceptions import ImmediateHttpResponse
from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from django.contrib import messages
from django.shortcuts import redirect

BITS_DOMAIN = "@pilani.bits-pilani.ac.in"


class BitsAdapter(DefaultSocialAccountAdapter):
    def pre_social_login(self, request, sociallogin):
        email = sociallogin.user.email.lower()

        if not email.endswith(BITS_DOMAIN):
            messages.error(request, "Please sign in with your BITS Pilani account.")
            raise ImmediateHttpResponse(redirect("/accounts/login/"))

    def save_user(self, request, sociallogin, form=None):
        user = super().save_user(request, sociallogin, form)

        year = user.email[1:5]
        if year.isdigit():
            user.joining_year = int(year)

        user.save()
        return user