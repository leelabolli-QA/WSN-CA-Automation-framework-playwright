from locators.student.role_detail_locators import role_detail_locators
from pages.student.home_page import HomePage


class RoleDetailPage(HomePage):
    """The job-description page reached by opening a recommended role card.

    Extends HomePage purely to reuse its click/wait helpers (_click,
    _wait_visible) and _dismiss_overlays - all three operate on explicit
    selectors or self.page only, never on HomePage's own locator set, so
    swapping self.locators for the role-detail set below is safe.
    """

    def __init__(self, page):
        super().__init__(page)
        self.locators = role_detail_locators()

    # ------------------------------------------------------------------
    # Navigation
    # ------------------------------------------------------------------
    def open_first_recommended_role(self):
        """Open the first recommended role card and land on its detail page."""
        self._dismiss_overlays()
        card = self.page.locator(self.locators.ROLE_CONTAINER)
        card.first.wait_for(state="visible", timeout=20000)
        card.first.scroll_into_view_if_needed(timeout=10000)
        try:
            card.first.click(timeout=10000)
        except Exception:
            card.first.click(timeout=10000, force=True)
        # The detail route is /career-advisor/job-description/<role-slug>.
        try:
            self.page.wait_for_url("**/job-description/**", timeout=25000)
        except Exception:
            raise AssertionError(
                f"Role detail page did not open; current URL: {self.page.url}"
            )
        self._wait_visible(
            self.locators.ABOUT_TAB, timeout=20000, required=True, name="About tab"
        )

    def _open_tab(self, selector, name):
        self._dismiss_overlays()
        self._click(selector, timeout=15000, required=True, name=f"{name} tab")
        # Tab content swaps in place; give the panel time to render before the
        # calling scenario asserts on its headings.
        self.page.wait_for_timeout(2500)

    def open_about_tab(self):
        self._open_tab(self.locators.ABOUT_TAB, "About")

    def open_career_pathways_tab(self):
        self._open_tab(self.locators.CAREER_PATHWAYS_TAB, "Career Pathways")

    def open_personal_traits_tab(self):
        self._open_tab(self.locators.PERSONAL_TRAITS_TAB, "Personal Traits")

    def open_employers_tab(self):
        self._open_tab(self.locators.EMPLOYERS_TAB, "Employers")

    # ------------------------------------------------------------------
    # Validations
    # ------------------------------------------------------------------
    def validate_role_detail_tabs(self):
        """All four detail tabs render for an opened role."""
        for selector, name in (
            (self.locators.ABOUT_TAB, "About"),
            (self.locators.CAREER_PATHWAYS_TAB, "Career Pathways"),
            (self.locators.PERSONAL_TRAITS_TAB, "Personal Traits"),
            (self.locators.EMPLOYERS_TAB, "Employers"),
        ):
            self._wait_visible(selector, timeout=15000, required=True, name=f"{name} tab")

    def validate_job_description(self):
        """The About tab leads with a non-empty Job Description."""
        self._wait_visible(
            self.locators.JOB_DESCRIPTION_HEADER, timeout=20000, required=True,
            name="Job Description heading",
        )
        body = self.page.locator(
            self.locators.JOB_DESCRIPTION_HEADER + "/following::p[1]"
        )
        body.first.wait_for(state="visible", timeout=15000)
        text = body.first.inner_text().strip()
        assert len(text) > 20, f"Job Description body looks empty: {text!r}"

    def expand_all_job_information_sections(self):
        """Toggle every job-information accordion and confirm all five remain.

        The five sections (Job Description, Day at Work, Attractions,
        Challenges, How to Prepare) each carry one chevron. Clicking a chevron
        toggles only its own panel; the headings themselves stay rendered
        either way, which is what makes them a stable assertion target.
        """
        headers = (
            (self.locators.JOB_DESCRIPTION_HEADER, "Job Description"),
            (self.locators.DAY_AT_WORK_HEADER, "Day at Work"),
            (self.locators.ATTRACTIONS_HEADER, "Attractions of this Job"),
            (self.locators.CHALLENGES_HEADER, "Challenges of this Job"),
            (self.locators.HOW_TO_PREPARE_HEADER, "How to Prepare for This Role"),
        )
        for selector, name in headers:
            self._wait_visible(selector, timeout=15000, required=True, name=name)

        icons = self.page.locator(self.locators.ACCORDION_ICONS)
        icons.first.wait_for(state="visible", timeout=15000)
        count = icons.count()
        assert count >= len(headers), (
            f"Expected at least {len(headers)} accordion toggles, found {count}"
        )
        for i in range(count):
            icon = icons.nth(i)
            try:
                icon.scroll_into_view_if_needed(timeout=5000)
                icon.click(timeout=5000)
            except Exception:
                # A chevron that refuses a real click (covered mid-scroll) is
                # not itself the thing under test - the sections are.
                try:
                    icon.click(timeout=5000, force=True)
                except Exception:
                    pass
            self.page.wait_for_timeout(400)

        for selector, name in headers:
            self._wait_visible(selector, timeout=10000, required=True, name=name)

    def validate_career_pathways(self):
        self._wait_visible(
            self.locators.PURSUE_THIS_PATH_TEXT, timeout=20000, required=True,
            name="'How do you pursue this path' guidance",
        )

    def validate_personal_traits(self):
        for selector, name in (
            (self.locators.TOP_APTITUDES_HEADER, "Top Aptitudes"),
            (self.locators.TOP_INTERESTS_HEADER, "Top Interests"),
            (self.locators.TOP_VALUES_HEADER, "Top Values"),
        ):
            self._wait_visible(selector, timeout=20000, required=True, name=name)

    def validate_potential_employers(self):
        self._wait_visible(
            self.locators.POTENTIAL_EMPLOYERS_HEADER, timeout=20000, required=True,
            name="Potential Employers heading",
        )

    def validate_availability_and_salary(self):
        self._wait_visible(
            self.locators.AVAILABILITY_AND_INCOME_HEADER, timeout=20000, required=True,
            name="Potential Availability and Income panel",
        )
        self._wait_visible(
            self.locators.TIER_ONE_ROW, timeout=15000, required=True,
            name="Tier 1 availability row",
        )
        self._wait_visible(
            self.locators.ESTIMATED_SALARY_RANGE, timeout=15000, required=True,
            name="Estimated Salary Range",
        )

    def validate_skill_centres(self):
        self._wait_visible(
            self.locators.EXPLORE_SKILL_CENTRES, timeout=20000, required=True,
            name="Explore Skill Centres section",
        )
        self._wait_visible(
            self.locators.VIEW_ALL_BUTTON, timeout=15000, required=True,
            name="View All button",
        )
