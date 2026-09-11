Feature: Role detail
  # The job-description page reached by opening a recommended role card. The
  # existing suite validated the recommendation LIST but never opened a role,
  # so none of this page was covered.
  #
  # The page splits into four tabs - About / Career Pathways / Personal Traits
  # / Employers. Each tab gets its own scenario so a regression is reported
  # against the tab that broke rather than buried in one long journey. Every
  # scenario re-opens the role itself, so they run independently and in any
  # order; none of them is part of a @sequential chain.

  @roledetail
  Scenario: Open a recommended role and validate its job description
    Given user is on homepage
    Then user opens the first recommended role
    Then user validates the role detail tabs
    Then user validates the job description of the role

  @roledetail
  Scenario: Job information sections expand on the role detail page
    Given user is on homepage
    Then user opens the first recommended role
    Then user expands all job information sections

  @roledetail
  Scenario: Career pathways are listed for a role
    Given user is on homepage
    Then user opens the first recommended role
    Then user opens the career pathways tab and validates the pathways

  @roledetail
  Scenario: Personal traits compare the profile against the role
    Given user is on homepage
    Then user opens the first recommended role
    Then user opens the personal traits tab and validates the traits

  @roledetail
  Scenario: Potential employers are listed for a role
    Given user is on homepage
    Then user opens the first recommended role
    Then user opens the employers tab and validates the potential employers

  @roledetail
  Scenario: Role availability and salary details are shown by city tier
    Given user is on homepage
    Then user opens the first recommended role
    Then user validates the availability and salary details of the role

  @roledetail
  Scenario: Skill centres are listed for a role
    Given user is on homepage
    Then user opens the first recommended role
    Then user validates the skill centres section of the role
