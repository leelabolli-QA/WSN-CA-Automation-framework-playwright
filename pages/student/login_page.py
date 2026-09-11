import time

from locators.student.login_locators import login_locators
from pages.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page):
        super().__init__(page)
        self.locators = login_locators()

    def click_no_thanks(self, timeout=15000):
        """Dismiss the web-push prompt if it is showing.

        `timeout` is how long to wait for the prompt to APPEAR. The default is
        unchanged for callers that expect it right after login. Callers that
        only probe speculatively - e.g. on the pre-login landing page, where
        the prompt never renders - should pass a short one: the full 15s wait
        is otherwise burned on every single scenario.
        """
        btn = self._first_visible(self.locators.NO_THANKS_BUTTON, timeout=timeout)
        try:
            btn.scroll_into_view_if_needed(timeout=3000)
        except Exception:
            pass
        try:
            btn.click(timeout=5000)
        except Exception:
            btn.click(timeout=5000, force=True)

    def click_login_button(self):
        login_btn = self.page.locator(self.locators.LOGIN_BUTTON).first
        login_btn.wait_for(state="visible", timeout=5000)
        try:
            login_btn.click(timeout=5000)
        except Exception:
            login_btn.click(timeout=5000, force=True)

    def _first_visible(self, xpath, timeout=10000):
        """Return whichever match for xpath is actually visible.

        This app renders duplicate elements sharing the same text/id (e.g. a
        hidden Sign Up tab's "Continue with Email" alongside the visible
        Login tab's), so a fixed ordinal index (.first / .last / [2]) is
        unreliable and can silently target the wrong, invisible copy —
        especially when force=True click fallbacks mask the mismatch.
        """
        locator = self.page.locator(xpath)
        locator.first.wait_for(state="attached", timeout=timeout)
        count = locator.count()
        for i in range(count):
            candidate = locator.nth(i)
            try:
                if candidate.is_visible():
                    return candidate
            except Exception:
                continue
        return locator.first

    def enter_email(self, email):
        continue_btn = self._first_visible(self.locators.CONTINUE_WITH_EMAIL)
        continue_btn.scroll_into_view_if_needed(timeout=5000)
        try:
            continue_btn.click(timeout=5000)
        except Exception:
            continue_btn.click(timeout=5000, force=True)

        email_input = self._first_visible(self.locators.EMAIL_INPUT, timeout=10000)
        email_input.fill(email)
        self.click(self.locators.NEXT_BUTTON, timeout=5000)

    def enter_password(self, password):
        self.fill(self.locators.PASSWORD_INPUT, password)

    def click_login(self):
        sign_in_btn = self.page.locator(self.locators.LOGIN_BUTTON).first
        # Use the dedicated LOGIN locator for the modal's submit button
        # instead of indexing LOGIN_BUTTON with .last — relying on
        # positional ordering is fragile if the DOM structure shifts.
        login_submit_btn = self.page.locator(self.locators.LOGIN)

        try:
            sign_in_btn.wait_for(state="visible", timeout=3000)
            try:
                sign_in_btn.click(timeout=5000)
            except Exception:
                sign_in_btn.click(timeout=5000, force=True)
            return
        except Exception:
            pass

        login_submit_btn.wait_for(state="visible", timeout=5000)
        try:
            login_submit_btn.click(timeout=5000)
        except Exception:
            login_submit_btn.click(timeout=5000, force=True)

    def wait_for_login_success(self, timeout=30000):
        self.page.locator(self.locators.MY_PROFILE).first.wait_for(
            state="visible",
            timeout=timeout,
        )

    def open_profile_menu(self):
        # MY_PROFILE is the profile container that opens the menu when
        # clicked. PROFILE_MENU was referenced here previously but was
        # never defined in login_locators, which would raise an
        # AttributeError as soon as logout() ran.
        profile = self.page.locator(self.locators.MY_PROFILE).first
        profile.wait_for(state="visible", timeout=15000)
        try:
            profile.click(timeout=5000)
        except Exception:
            profile.click(timeout=5000, force=True)

    def click_logout(self):
        logout = self.page.locator(self.locators.LOGOUT).first
        logout.wait_for(state="visible", timeout=15000)
        try:
            logout.click(timeout=5000)
        except Exception:
            logout.click(timeout=5000, force=True)

    def logout(self):
        self.open_profile_menu()
        self.click_logout()

    def login_with_credentials(self, username, password):
        self.enter_email(username)
        self.enter_password(password)
        self.click_login()

    def ensure_logged_in(self, username, password):
        if self.is_logged_in():
            return

        if not self.is_login_form_open():
            self.click_login_button()

        # Wait for a *visible* "Continue with Email" — not just any match,
        # since a hidden duplicate can be attached without the real modal
        # having opened. See _first_visible() for why ordinal indexing
        # (.first/.last) isn't reliable here.
        try:
            self._first_visible(self.locators.CONTINUE_WITH_EMAIL, timeout=10000)
        except Exception:
            raise Exception("Login form did not open. Cannot log in.")

        self.login_with_credentials(username, password)
        self.wait_for_login_success(timeout=30000)

    def is_login_form_open(self):
        try:
            self._first_visible(self.locators.CONTINUE_WITH_EMAIL, timeout=1000)
            return True
        except Exception:
            return False

    def is_logged_in(self):
        # A plain instantaneous is_visible() races against the app's
        # post-login redirect (login confirmation -> dashboard), which can
        # briefly unmount the profile icon and produce a false negative right
        # after a successful login. Give it a short grace period instead.
        try:
            self.page.locator(self.locators.MY_PROFILE).first.wait_for(
                state="visible", timeout=5000
            )
            return True
        except Exception:
            return False

    def is_logged_out(self):
        try:
            self.page.locator(self.locators.LOGIN_BUTTON).first.wait_for(
                state="visible",
                timeout=10000,
            )
            return True
        except Exception:
            return False
    # ------------------------------------------------------------------
    # Negative / validation auth flows.
    #
    # The happy-path helpers above (enter_email / login_with_credentials)
    # deliberately drive straight through the modal. The validation scenarios
    # need to stop between steps and inspect state - whether a button is still
    # disabled, what the password field's type attribute is, which email the
    # form kept - so each stage is exposed separately here rather than being
    # folded into one call. Every lookup goes through _first_visible() for the
    # hidden-duplicate reason documented on that method.
    # ------------------------------------------------------------------
    def open_email_login_form(self):
        """From the landing page: open the sign-in modal and choose Continue with Email."""
        if not self.is_login_form_open():
            self.click_login_button()
        btn = self._first_visible(self.locators.CONTINUE_WITH_EMAIL_ANY, timeout=15000)
        try:
            btn.click(timeout=5000)
        except Exception:
            btn.click(timeout=5000, force=True)
        self._first_visible(self.locators.EMAIL_INPUT_ANY, timeout=15000)

    def open_email_signup_form(self):
        """From the landing page: open the Create Now (sign-up) flow's email form."""
        create = self._first_visible(self.locators.CREATE_NOW_BUTTON, timeout=15000)
        try:
            create.click(timeout=5000)
        except Exception:
            create.click(timeout=5000, force=True)
        btn = self._first_visible(self.locators.CONTINUE_WITH_EMAIL_ANY, timeout=15000)
        try:
            btn.click(timeout=5000)
        except Exception:
            btn.click(timeout=5000, force=True)
        self._first_visible(self.locators.EMAIL_INPUT_ANY, timeout=15000)

    def type_email(self, email):
        """Fill the email field WITHOUT submitting, so validation state can be read."""
        field = self._first_visible(self.locators.EMAIL_INPUT_ANY, timeout=10000)
        field.fill(email)
        # The Next button's enabled/disabled state is re-computed on input;
        # give the app a moment to apply it before it is asserted on.
        self.page.wait_for_timeout(1000)

    def current_email_value(self):
        return self._first_visible(self.locators.EMAIL_INPUT_ANY, timeout=10000).input_value()

    def is_next_enabled(self):
        return not self._first_visible(self.locators.NEXT_BUTTON_ANY, timeout=10000).is_disabled()

    def click_next_after_email(self):
        btn = self._first_visible(self.locators.NEXT_BUTTON_ANY, timeout=10000)
        try:
            btn.click(timeout=5000)
        except Exception:
            btn.click(timeout=5000, force=True)
        self.page.wait_for_timeout(3000)

    def type_password(self, password):
        field = self._first_visible(self.locators.PASSWORD_INPUT, timeout=15000)
        field.fill(password)
        self.page.wait_for_timeout(800)

    def is_login_enabled(self):
        return not self._first_visible(self.locators.LOGIN, timeout=10000).is_disabled()

    def submit_password_login(self):
        btn = self._first_visible(self.locators.LOGIN, timeout=10000)
        try:
            btn.click(timeout=5000)
        except Exception:
            btn.click(timeout=5000, force=True)
        self.page.wait_for_timeout(4000)

    def password_error_text(self):
        """Return the inline wrong-password message, or None if it never rendered."""
        try:
            # Same duplicate-DOM hazard as is_otp_step - resolve the visible copy.
            err = self._first_visible(self.locators.PASSWORD_ERROR, timeout=15000)
            return err.inner_text().strip() if err.is_visible() else None
        except Exception:
            return None

    def password_field_type(self):
        return self._first_visible(
            self.locators.PASSWORD_INPUT, timeout=10000
        ).get_attribute("type")

    def toggle_password_visibility(self):
        btn = self.page.locator(self.locators.SHOW_PASSWORD_TOGGLE).first
        btn.wait_for(state="visible", timeout=10000)
        try:
            btn.click(timeout=5000)
        except Exception:
            btn.click(timeout=5000, force=True)
        self.page.wait_for_timeout(800)

    def click_edit_email(self):
        btn = self._first_visible(self.locators.EDIT_EMAIL_BUTTON, timeout=10000)
        try:
            btn.click(timeout=5000)
        except Exception:
            btn.click(timeout=5000, force=True)
        self.page.wait_for_timeout(2500)

    def click_forgot_password(self):
        btn = self._first_visible(self.locators.FORGOT_PASSWORD_BUTTON, timeout=10000)
        try:
            btn.click(timeout=5000)
        except Exception:
            btn.click(timeout=5000, force=True)
        self.page.wait_for_timeout(3500)

    def is_password_step(self):
        try:
            self._first_visible(self.locators.PASSWORD_INPUT, timeout=10000)
            return True
        except Exception:
            return False

    def is_otp_step(self):
        """Whether the OTP verification step is showing.

        Resolved via _first_visible, NOT .first: the app sometimes renders a
        second, HIDDEN copy of the OTP field (the duplicate-DOM problem that
        _first_visible documents). When it does, .first is the hidden one and
        waiting for it to become visible times out even though the step is
        plainly on screen - which is how this failed on prod while passing
        on dev. The DOM varies run to run, so .first is never safe here.
        """
        try:
            return self._first_visible(
                self.locators.OTP_INPUT, timeout=20000
            ).is_visible()
        except Exception:
            return False

    def open_language_dropdown(self):
        dd = self._first_visible(self.locators.LANGUAGE_DROPDOWN, timeout=15000)
        try:
            dd.click(timeout=5000)
        except Exception:
            dd.click(timeout=5000, force=True)
        self.page.wait_for_timeout(2000)

    def language_options(self):
        """Return the de-duplicated list of languages offered on the guest page.

        The dropdown renders each language twice (one entry per rendered copy of
        the landing page), so the raw option list is collapsed to unique labels.
        """
        loc = self.page.locator(self.locators.LANGUAGE_OPTION)
        loc.first.wait_for(state="visible", timeout=10000)
        seen = []
        for i in range(loc.count()):
            try:
                text = loc.nth(i).inner_text().strip()
            except Exception:
                continue
            if text and text not in seen:
                seen.append(text)
        return seen

    def is_forgot_password_page(self):
        """Confirm the reset page rendered its submit button.

        Resolved through _first_visible rather than BasePage.wait_for_element:
        the button is rendered twice, and a non-.first locator trips
        Playwright's strict mode instead of just waiting.
        """
        try:
            self._first_visible(self.locators.RESET_PASSWORD_BUTTON, timeout=15000)
            return True
        except Exception:
            return False

    def wait_for_logged_out(self, timeout=30000):
        """Block until the app has actually torn the session down.

        logout() only clicks the menu item - the session is cleared
        asynchronously and the app then redirects to /login. Navigating before
        that completes lands back on the authenticated page with the session
        still live, so anything asserting on signed-out behaviour has to wait
        for this first.

        is_logged_out() is deliberately NOT reused here: it waits for the
        landing page's Login *button*, which does not exist on the /login route
        that logout redirects to, so it would time out on a perfectly good
        logout. The real signal is the profile avatar disappearing.
        """
        deadline = time.monotonic() + (timeout / 1000.0)
        while time.monotonic() < deadline:
            try:
                profile = self.page.locator(self.locators.MY_PROFILE)
                signed_out = profile.count() == 0 or not profile.first.is_visible()
            except Exception:
                signed_out = True
            if signed_out and any(p in self.page.url for p in ('/login', '/guest')):
                return True
            self.page.wait_for_timeout(500)
        return False
