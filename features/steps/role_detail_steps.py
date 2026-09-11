"""Step definitions for the job-description (role detail) page.

Reached by opening any recommended role card from the Matched Roles page. The
page splits into four tabs - About / Career Pathways / Personal Traits /
Employers - each of which is validated by its own scenario so a regression in
one tab is reported against that tab rather than one long opaque journey.
"""

from behave import then

from pages.student.role_detail_page import RoleDetailPage


def _role_detail_page(context) -> RoleDetailPage:
    if not hasattr(context, "role_detail_page"):
        context.role_detail_page = RoleDetailPage(context.page)
    return context.role_detail_page


@then("user opens the first recommended role")
def step_open_first_recommended_role(context):
    _role_detail_page(context).open_first_recommended_role()


@then("user validates the role detail tabs")
def step_validate_role_detail_tabs(context):
    _role_detail_page(context).validate_role_detail_tabs()


@then("user validates the job description of the role")
def step_validate_job_description(context):
    _role_detail_page(context).validate_job_description()


@then("user expands all job information sections")
def step_expand_all_job_information_sections(context):
    page = _role_detail_page(context)
    page.open_about_tab()
    page.expand_all_job_information_sections()


@then("user opens the career pathways tab and validates the pathways")
def step_open_career_pathways_tab(context):
    page = _role_detail_page(context)
    page.open_career_pathways_tab()
    page.validate_career_pathways()


@then("user opens the personal traits tab and validates the traits")
def step_open_personal_traits_tab(context):
    page = _role_detail_page(context)
    page.open_personal_traits_tab()
    page.validate_personal_traits()


@then("user opens the employers tab and validates the potential employers")
def step_open_employers_tab(context):
    page = _role_detail_page(context)
    page.open_employers_tab()
    page.validate_potential_employers()


@then("user validates the availability and salary details of the role")
def step_validate_availability_and_salary(context):
    page = _role_detail_page(context)
    page.open_about_tab()
    page.validate_availability_and_salary()


@then("user validates the skill centres section of the role")
def step_validate_skill_centres(context):
    page = _role_detail_page(context)
    page.open_about_tab()
    page.validate_skill_centres()
