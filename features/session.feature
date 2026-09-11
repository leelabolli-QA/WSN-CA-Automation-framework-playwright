Feature: Session and route protection
  # Covers what the existing suite never exercised: what a signed-out visitor
  # is allowed to reach, and whether an authenticated session actually
  # survives a reload and is genuinely torn down by logout.
  #
  # Only the first scenario is @loggedout. The other two need a real session
  # first, so they let features/environment.py log in as usual and then act on
  # that session themselves.

  @loggedout @session @security
  Scenario: Matched roles page is not reachable without signing in
    Given user is on the login page
    When user opens the matched roles page directly
    Then the guest landing page should be shown

  @session
  Scenario: Session survives a page reload
    Given user is on homepage
    When user reloads the page
    Then user should be logged in successfully
    Then user should remain on the matched roles page

  @session @security
  Scenario: Logout ends the session and blocks the matched roles page
    Given user is on homepage
    Then user logout
    Then the session should be ended
    When user opens the matched roles page directly
    Then the guest landing page should be shown
