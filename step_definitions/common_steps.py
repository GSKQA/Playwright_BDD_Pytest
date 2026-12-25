import time
from pytest_bdd import given, when, then
from page_objects.common_page import CommonPage
from utilites import file_handling as fh
from utilites import logger as log

logger = log.setup_logger("common_steps")

@given("user login to the application")
def login_to_application(page):
    """
    ************************************************************
    Author: Nagaraju B
    Creation Date: Oct 2026
    Purpose: This function is used to login to the application
    ************************************************************
    """
    current_function_name = fh.get_function_name()
    try:

        login_page = CommonPage(page)
        login_page.login_to_application()

        logger.info(f"Function: {current_function_name} - Successfully logged in to the application.")

    except Exception as e:
        error_msg = (
            f"Function: {current_function_name} - "
            f"Failed to login to the application. Reason: {e}"
        )
        logger.exception(error_msg)
        raise RuntimeError(error_msg) from e

@then("logout from application")
def logout_from_application(page):
    """
    ************************************************************
    Author: Nagaraju B
    Creation Date: Oct 2026
    Purpose: This function is used to logout from the application
    ************************************************************
    """
    current_function_name = fh.get_function_name()
    try:

        login_page = CommonPage(page)
        login_page.logout_from_application()

        logger.info(f"Function: {current_function_name} - Successfully logged out from the application.")

    except Exception as e:
        error_msg = (
            f"Function: {current_function_name} - "
            f"Failed to logout from the application. Reason: {e}"
        )
        logger.exception(error_msg)
        raise RuntimeError(error_msg) from e



