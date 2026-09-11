class role_detail_locators:
    """Locators for the job-description (role detail) page.

    Reached by clicking any recommended role card on the Matched Roles page.
    The page is organised as four tabs - About / Career Pathways / Personal
    Traits / Employers - each rendering its own set of <h4> section headings.
    Tab labels are <div>; every section heading below them is an <h4>, which is
    why the two are matched with different tag names here.

    Every text match uses normalize-space(): several of these labels carry
    surrounding whitespace in the markup, so a plain text()='...' comparison
    silently matches nothing (which is exactly how the Career Pathways and
    salary assertions first failed).
    """

    # A recommended role card on the Matched Roles page - the entry point.
    ROLE_CONTAINER = "//div[contains(@class,'role-container')]"

    # Tabs
    ABOUT_TAB = "//div[normalize-space(text())='About']"
    CAREER_PATHWAYS_TAB = "//div[normalize-space(text())='Career Pathways']"
    PERSONAL_TRAITS_TAB = "//div[normalize-space(text())='Personal Traits']"
    EMPLOYERS_TAB = "//div[normalize-space(text())='Employers']"

    # About tab - job information accordions
    JOB_DESCRIPTION_HEADER = "//h4[normalize-space(text())='Job Description']"
    DAY_AT_WORK_HEADER = "//h4[normalize-space(text())='Day at Work']"
    ATTRACTIONS_HEADER = "//h4[normalize-space(text())='Attractions of this Job']"
    CHALLENGES_HEADER = "//h4[normalize-space(text())='Challenges of this Job']"
    HOW_TO_PREPARE_HEADER = "//h4[normalize-space(text())='How to Prepare for This Role']"
    # One collapse/expand chevron per accordion section (5 on the About tab).
    ACCORDION_ICONS = "//img[contains(@class,'accordion_icon')]"

    # About tab - availability / salary panel
    AVAILABILITY_AND_INCOME_HEADER = "//h4[normalize-space(text())='Potential Availability and Income']"
    ESTIMATED_SALARY_RANGE = "//p[normalize-space(text())='Estimated Salary Range:']"
    TIER_ONE_ROW = "//*[contains(text(),'Tier 1')]"

    # About tab - skill centres
    EXPLORE_SKILL_CENTRES = "//*[contains(text(),'Explore Skill Centres')]"
    VIEW_ALL_BUTTON = "//button[normalize-space(text())='View All']"

    # Career Pathways tab
    PURSUE_THIS_PATH_TEXT = "//span[normalize-space(text())='How do you pursue this path:']"

    # Personal Traits tab
    TOP_APTITUDES_HEADER = "//h4[normalize-space(text())='Top Aptitudes']"
    TOP_INTERESTS_HEADER = "//h4[normalize-space(text())='Top Interests']"
    TOP_VALUES_HEADER = "//h4[normalize-space(text())='Top Values']"

    # Employers tab
    POTENTIAL_EMPLOYERS_HEADER = "//h4[normalize-space(text())='Potential Employers']"
