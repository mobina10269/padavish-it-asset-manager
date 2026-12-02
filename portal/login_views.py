import random

from django.contrib.auth import views as auth_views


class CaptchaLoginView(auth_views.LoginView):
    """Login view with a small session-backed arithmetic CAPTCHA."""
    template_name = "registration/login.html"
    redirect_authenticated_user = True

    def _new_captcha(self):
        left = random.SystemRandom().randint(2, 9)
        right = random.SystemRandom().randint(1, 9)
        self.request.session["login_captcha_answer"] = str(left + right)
        self.request.session["login_captcha_left"] = left
        self.request.session["login_captcha_right"] = right

    def get_context_data(self, **kwargs):
        if "login_captcha_answer" not in self.request.session:
            self._new_captcha()
        context = super().get_context_data(**kwargs)
        context["captcha_left"] = self.request.session.get("login_captcha_left", 0)
        context["captcha_right"] = self.request.session.get("login_captcha_right", 0)
        return context

    def form_valid(self, form):
        answer = str(self.request.POST.get("captcha_answer", "")).strip()
        translation = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")
        answer = answer.translate(translation)
        expected = str(self.request.session.get("login_captcha_answer", ""))
        if not expected or answer != expected:
            form.add_error(None, "پاسخ کد امنیتی صحیح نیست. دوباره تلاش کنید.")
            self._new_captcha()
            return self.form_invalid(form)
        self.request.session.pop("login_captcha_answer", None)
        self.request.session.pop("login_captcha_left", None)
        self.request.session.pop("login_captcha_right", None)
        return super().form_valid(form)
