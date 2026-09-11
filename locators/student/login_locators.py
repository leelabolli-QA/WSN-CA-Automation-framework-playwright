class login_locators:
    NO_THANKS_BUTTON ="//button[text()='No thanks']"
    LOGIN_BUTTON ="(//button[text()='Login'])[1]"
    CONTINUE_WITH_EMAIL ="(//span[text()='Continue with Email'])[2]"
    EMAIL_INPUT ="(//input[@placeholder='Enter your Email ID'])[2]"
    NEXT_BUTTON ="(//button[text()='Next'])[2]"
    PASSWORD_INPUT ="//input[@placeholder='Enter your password']"
    LOGIN="//button[text()='Login']"
    MY_PROFILE ="//div[contains(@class,'profile_container')]"
    LOGOUT = "//h1[text()='Logout']"

    # ------------------------------------------------------------------
    # Negative / validation auth flows.
    #
    # The indexed locators above ([1] / [2]) target the one copy of a control
    # that happens to be visible in the happy-path login modal. The validation
    # scenarios need to *inspect* those controls (is the button disabled? what
    # is the field's type?) rather than just click them, so they use unindexed
    # variants resolved through LoginPage._first_visible() - the app renders a
    # hidden duplicate of the Sign Up tab alongside the Login tab, so a fixed
    # ordinal can silently point at the wrong, invisible copy.
    # ------------------------------------------------------------------
    EMAIL_INPUT_ANY = "//input[@placeholder='Enter your Email ID']"
    NEXT_BUTTON_ANY = "//button[text()='Next']"
    CONTINUE_WITH_EMAIL_ANY = "//span[text()='Continue with Email']"
    CREATE_NOW_BUTTON = "//button[text()='Create Now']"

    # Shown under the password field after submitting a wrong password.
    PASSWORD_ERROR = "//span[text()='The password you entered is incorrect']"
    # The eye icon inside the password field wrapper; it is a text-less button,
    # so it is addressed by position relative to the password input rather than
    # by a label.
    SHOW_PASSWORD_TOGGLE = "//input[@placeholder='Enter your password']/following::button[1]"
    # Returns from the password step to the email step, keeping the typed email.
    EDIT_EMAIL_BUTTON = "//button[text()='Edit']"
    FORGOT_PASSWORD_BUTTON = "//button[text()='Forgot Password']"
    # Scoped to the submit button: a bare //*[contains(text(),...)] matched the
    # same button twice and tripped Playwright strict mode.
    RESET_PASSWORD_BUTTON = "//button[normalize-space(text())='Reset Password']"

    # An email with no account is routed to OTP verification instead of the
    # password step.
    OTP_INPUT = "//input[@placeholder='Enter the OTP']"
    VERIFY_BUTTON = "//button[text()='Verify']"
    RESEND_OTP_BUTTON = "//button[text()='Resend OTP']"

    # Pre-login language selector on the guest landing page.
    LANGUAGE_DROPDOWN = "//div[contains(@class,'language-dropdown')]"
    LANGUAGE_OPTION = "//div[contains(@class,'ant-select-item-option')]"
