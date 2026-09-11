Feature: Login validation
    Scenario: Valid login
        Given user is on the login page
        When user enters valid credentials
        Then user should be logged in successfully

    

    # ------------------------------------------------------------------
    # Negative / validation coverage for the sign-in modal.
    #
    # Every scenario below is tagged @loggedout: features/environment.py skips
    # its usual auto-login for those, so the browser really does start signed
    # out and the modal's own behaviour is what gets asserted. Without the tag
    # the hook would already have logged the session in and these would be
    # testing nothing.
    # ------------------------------------------------------------------
    @loggedout @negative
    Scenario: Login is rejected with an incorrect password
        Given user is on the login page
        When user opens the email login form
        And user enters the registered email
        And user continues to the next step
        And user types an incorrect password
        And user submits the password
        Then user should see the incorrect password error

    @loggedout @validation
    Scenario: Login button stays disabled until a password is entered
        Given user is on the login page
        When user opens the email login form
        And user enters the registered email
        And user continues to the next step
        Then the login button should be disabled
        When user types an incorrect password
        Then the login button should be enabled

    @loggedout @validation
    Scenario: Next button stays disabled for a malformed email address
        Given user is on the login page
        When user opens the email login form
        And user enters a malformed email
        Then the next button should be disabled
        When user enters the registered email
        Then the next button should be enabled

    @loggedout @validation
    Scenario: Password is masked and can be revealed
        Given user is on the login page
        When user opens the email login form
        And user enters the registered email
        And user continues to the next step
        And user types an incorrect password
        Then the password should be masked
        When user toggles password visibility
        Then the password should be revealed

    @loggedout @validation
    Scenario: Edit returns to the email step with the email preserved
        Given user is on the login page
        When user opens the email login form
        And user enters the registered email
        And user continues to the next step
        Then the password step should be shown
        When user edits the entered email
        Then the email step should retain the entered email

    @loggedout
    Scenario: Forgot Password opens the password reset page
        Given user is on the login page
        When user opens the email login form
        And user enters the registered email
        And user continues to the next step
        And user clicks on forgot password
        Then the forgot password page should open

    @loggedout @negative
    Scenario: Unregistered email is routed to OTP verification
        Given user is on the login page
        When user opens the email login form
        And user enters an unregistered email
        And user continues to the next step
        Then the OTP verification step should be shown

    @loggedout @negative
    Scenario: Signup with an already registered email is routed to password login
        Given user is on the login page
        When user opens the email signup form
        And user enters the registered email
        And user continues to the next step
        Then the password step should be shown

    @loggedout
    Scenario: Guest landing page offers English and Hindi
        Given user is on the login page
        Then the guest landing page should offer English and Hindi
