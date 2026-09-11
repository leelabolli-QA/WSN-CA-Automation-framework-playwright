"""Step definitions for negative / validation authentication and session flows.

These scenarios deliberately stop part-way through the sign-in modal to assert
on its state (disabled buttons, masked fields, inline errors) instead of
driving straight through to a successful login, so they use the granular
LoginPage helpers (type_email / is_next_enabled / ...) rather than
ensure_logged_in().

Scenarios that must begin from a signed-out browser carry the @loggedout tag,
which features/environment.py honours by skipping its usual auto-login.
"""

from behave import then, when

from utils.config import Config

# An address with no account on the platform. The app routes an unrecognised
# email into OTP-based sign-up rather than the password step, which is the
# behaviour "Unregistered email is routed to OTP verification" pins down.
UNREGISTERED_EMAIL = "wsn-ca-unregistered-user@yopmail.com"
MALFORMED_EMAIL = "not-an-email"
WRONG_PASSWORD = "WrongPassword@999"

# The protected landing route; a signed-out visit must bounce to /guest.
PROTECTED_PATH = "/career-advisor/matched-roles"
GUEST_PATH = "/guest"


# ----------------------------------------------------------------------
# Opening the email form
# ----------------------------------------------------------------------
@when("user opens the email login form")
def step_open_email_login_form(context):
    context.login_page.open_email_login_form()


@when("user opens the email signup form")
def step_open_email_signup_form(context):
    context.login_page.open_email_signup_form()


# ----------------------------------------------------------------------
# Entering an email
# ----------------------------------------------------------------------
@when("user enters the registered email")
def step_enter_registered_email(context):
    context.login_page.type_email(Config.USERNAME)


@when("user enters a malformed email")
def step_enter_malformed_email(context):
    context.login_page.type_email(MALFORMED_EMAIL)


@when("user enters an unregistered email")
def step_enter_unregistered_email(context):
    context.login_page.type_email(UNREGISTERED_EMAIL)


@when("user continues to the next step")
def step_continue_to_next_step(context):
    assert context.login_page.is_next_enabled(), (
        "Next button is disabled; cannot continue past the email step"
    )
    context.login_page.click_next_after_email()


# ----------------------------------------------------------------------
# Email-step validation assertions
# ----------------------------------------------------------------------
@then("the next button should be disabled")
def step_next_disabled(context):
    assert not context.login_page.is_next_enabled(), (
        "Next button is enabled for an invalid email address"
    )


@then("the next button should be enabled")
def step_next_enabled(context):
    assert context.login_page.is_next_enabled(), (
        "Next button is disabled for a valid email address"
    )


# ----------------------------------------------------------------------
# Password step
# ----------------------------------------------------------------------
@when("user types an incorrect password")
def step_type_incorrect_password(context):
    context.login_page.type_password(WRONG_PASSWORD)


@when("user submits the password")
def step_submit_password(context):
    context.login_page.submit_password_login()


@then("the login button should be disabled")
def step_login_disabled(context):
    assert not context.login_page.is_login_enabled(), (
        "Login button is enabled before any password was entered"
    )


@then("the login button should be enabled")
def step_login_enabled(context):
    assert context.login_page.is_login_enabled(), (
        "Login button is still disabled after entering a password"
    )


@then("user should see the incorrect password error")
def step_incorrect_password_error(context):
    error = context.login_page.password_error_text()
    assert error, "No inline error was shown for an incorrect password"
    assert "incorrect" in error.lower(), f"Unexpected error message: {error!r}"
    assert not context.login_page.is_logged_in(), (
        "User was logged in despite submitting an incorrect password"
    )


@then("the password should be masked")
def step_password_masked(context):
    field_type = context.login_page.password_field_type()
    assert field_type == "password", (
        f"Password field is not masked; type attribute is {field_type!r}"
    )


@when("user toggles password visibility")
def step_toggle_password_visibility(context):
    context.login_page.toggle_password_visibility()


@then("the password should be revealed")
def step_password_revealed(context):
    field_type = context.login_page.password_field_type()
    assert field_type == "text", (
        f"Password was not revealed; type attribute is {field_type!r}"
    )


@then("the password step should be shown")
def step_password_step_shown(context):
    assert context.login_page.is_password_step(), (
        f"Password step did not open; current URL: {context.page.url}"
    )


@then("the OTP verification step should be shown")
def step_otp_step_shown(context):
    assert context.login_page.is_otp_step(), (
        f"OTP verification step did not open; current URL: {context.page.url}"
    )


# ----------------------------------------------------------------------
# Edit email / forgot password
# ----------------------------------------------------------------------
@when("user edits the entered email")
def step_edit_entered_email(context):
    context.login_page.click_edit_email()


@then("the email step should retain the entered email")
def step_email_retained(context):
    value = context.login_page.current_email_value()
    assert value == Config.USERNAME, (
        f"Email step lost the entered address: expected {Config.USERNAME!r}, got {value!r}"
    )


@when("user clicks on forgot password")
def step_click_forgot_password(context):
    context.login_page.click_forgot_password()


@then("the forgot password page should open")
def step_forgot_password_page(context):
    assert "forgot-password" in context.page.url, (
        f"Forgot Password page did not open; current URL: {context.page.url}"
    )
    assert context.login_page.is_forgot_password_page(), (
        "Forgot Password page opened but its Reset Password button never rendered"
    )


# ----------------------------------------------------------------------
# Guest landing page
# ----------------------------------------------------------------------
@then("the guest landing page should offer English and Hindi")
def step_guest_languages(context):
    context.login_page.open_language_dropdown()
    options = context.login_page.language_options()
    assert "English" in options, f"English missing from language options: {options}"
    assert "Hindi" in options, f"Hindi missing from language options: {options}"


# ----------------------------------------------------------------------
# Session / route protection
# ----------------------------------------------------------------------
@when("user opens the matched roles page directly")
def step_open_protected_route(context):
    context.login_page.goto(Config.BASE_URL + PROTECTED_PATH)
    # The redirect to /guest happens client-side after the app boots.
    context.page.wait_for_timeout(6000)


@then("the guest landing page should be shown")
def step_guest_landing_shown(context):
    assert GUEST_PATH in context.page.url, (
        f"Expected a redirect to the guest landing page, landed on {context.page.url}"
    )
    assert context.login_page.is_logged_out(), (
        "Guest landing page did not offer a Login button"
    )


@when("user reloads the page")
def step_reload_page(context):
    context.page.reload(wait_until="domcontentloaded")
    context.page.wait_for_timeout(6000)
    try:
        context.login_page.click_no_thanks()
    except Exception:
        pass


@then("user should remain on the matched roles page")
def step_remain_on_matched_roles(context):
    assert PROTECTED_PATH in context.page.url, (
        f"Reload did not stay on the matched roles page; current URL: {context.page.url}"
    )


@then("the session should be ended")
def step_session_ended(context):
    """Wait for logout to actually clear the session.

    Without this the next step navigates while the sign-out request is still
    in flight and the app happily serves the authenticated page again - the
    session looks intact purely because the test outran it.
    """
    assert context.login_page.wait_for_logged_out(timeout=30000), (
        f"Session was not torn down after logout; current URL: {context.page.url}"
    )
