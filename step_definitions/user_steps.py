from pytest_bdd import given, when, then
from page_objects.user_page import UserPage
from utilites import file_handling as fh
from utilites import logger as log
from page_objects.common_page import CommonPage
from pytest_bdd import when, parsers
from utilites import mis_functions as mf


logger = log.setup_logger("user_steps")

@when("create user with mandatory fields")
def create_user_with_mandatory_fields(page):
    """
    #@when(parsers.parse("create user with mandatory fields"))
    ************************************************************
    Author: Nagaraju B
    Creation Date: Oct 2026
    Purpose: Used to create the user with mandatory fields
    ************************************************************
    """
    current_function_name = fh.get_function_name()
    Username = None

    try:
        timestamp = mf.timestamp()
        common_page = CommonPage(page)
        common_page.navigate_to_module("Users", None)
        user_page = UserPage(page)
        test_data = fh.read_test_data("Users",current_function_name)
        Username = test_data["Username"]+timestamp
        Password = test_data["Password"]+timestamp
        access_level = None
        FirstName = test_data["FirstName"]+timestamp
        LastName = test_data["LastName"]+timestamp
        create_user_scenario = test_data["create_user_scenario"]
        int_result = user_page.user_creation(Username,Password,access_level,FirstName,LastName,create_user_scenario)
        if int_result==1:
            msg = f"User - '{Username}' - created successfully"
            print(msg)
            logger.info(msg)
        else:
            msg = f"Failed to create the user - '{Username}' "
            print(msg)
            raise AssertionError(msg)

        logger.info(f"Function: {current_function_name} - Successfully Created the user - {Username}")

    except Exception as e:
        error_msg = (
            f"Function: {current_function_name} - "
            f"Failed to create the user - '{Username}'. Reason: {e}"
        )
        logger.exception(error_msg)
        raise RuntimeError(error_msg) from e

@when("Verify duplicate user creation")
def duplicate_user(page):
    """
    ************************************************************
    Author: Nagaraju B
    Creation Date: Oct 2026
    Purpose: Used to verify duplicate user creation
    ************************************************************
    """
    current_function_name = fh.get_function_name()
    Username = None

    try:
        timestamp = mf.timestamp()
        user_page = UserPage(page)
        test_data = fh.read_test_data("Users",current_function_name)
        Username = test_data["Username"]+timestamp
        Password = test_data["Password"]+timestamp
        access_level = None
        FirstName = test_data["FirstName"]+timestamp
        LastName = test_data["LastName"]+timestamp
        create_user_scenario = test_data["create_user_scenario"]
        int_result = user_page.user_creation(Username, Password, access_level, FirstName, LastName,
                                             create_user_scenario)
        print(f"Duplicate user creation result: {int_result}")
        if int_result==1:
            msg = f"Duplicate User - '{Username}' - created successfully"
            print(msg)
            logger.info(msg)
        else:
            msg = f"Failed to create the Duplicate User - '{Username}' "
            print(msg)
            raise AssertionError(msg)

        int_result = user_page.user_creation(Username, Password, access_level, FirstName, LastName,
                                             create_user_scenario)
        if int_result == 3:
            msg = f"Duplicate user creation is verified successfully for Duplicate User - '{Username}'"
            print(msg)
            logger.info(msg)
        else:
            msg = f"Failed to verify duplicate user creation for Duplicate User - '{Username}' "
            print(msg)
            raise AssertionError(msg)

        logger.info(f"Function: {current_function_name} - Successfully verified duplicate user creation for the user - {Username}")

    except Exception as e:
        error_msg = (
            f"Function: {current_function_name} - "
            f"Failed to verify duplicate user creation for user - '{Username}'. Reason: {e}"
        )
        logger.exception(error_msg)
        raise RuntimeError(error_msg) from e


@when("verify error message without data")
def verify_error_msg_without_data(page):
    """
    ************************************************************
    Author: Nagaraju B
    Creation Date: Oct 2026
    Purpose: Used to verify the error message when no data is provided
    ************************************************************
    """
    current_function_name = fh.get_function_name()
    Username = None

    try:
        common_page = CommonPage(page)
        common_page.navigate_to_module("Users", None)
        user_page = UserPage(page)
        test_data = fh.read_test_data("Users",current_function_name)
        Username = None
        Password = None
        access_level = None
        FirstName = None
        LastName = None
        create_user_scenario = test_data["create_user_scenario"]
        int_result = user_page.user_creation(Username,Password,access_level,FirstName,LastName,create_user_scenario)
        if int_result==2: # Purpose mistake
            msg = f"User - '{Username}' - creation failed as expected due to missing mandatory fields"
            print(msg)
            logger.info(msg)
        else:
            msg = f"Failed to create the user - '{Username}' or unexpected behavior occurred"
            print(msg)
            raise AssertionError(msg)

        logger.info(f"Function: {current_function_name} - Successfully verified error message for user creation without mandatory fields for the user - {Username}")

    except Exception as e:
        error_msg = (
            f"Function: {current_function_name} - "
            f"Failed to verify error message for user creation without mandatory fields for the user - '{Username}'. Reason: {e}"
        )
        logger.exception(error_msg)
        raise RuntimeError(error_msg) from e


@when(parsers.parse("create_multiple_user_'{Username}'"))
def create_multiple_users(
        page, Username):

    current_function_name = fh.get_function_name()
    User_name = None

    try:

        timestamp = mf.timestamp()
        common_page = CommonPage(page)
        common_page.navigate_to_module("Users", None)

        user_page = UserPage(page)
        User_name = Username + timestamp
        Pass_word = User_name
        First_Name = User_name
        Last_Name = User_name

        access_level = None
        create_user_scenario = "success"

        int_result = user_page.user_creation(
            User_name,
            Pass_word,
            access_level,
            First_Name,
            Last_Name,
            create_user_scenario
        )

        if int_result == 1:
            msg = f"User '{User_name}' created successfully"
            print(msg)
            logger.info(msg)

        else:
            raise AssertionError(
                f"Failed to create user '{User_name}'"
            )

    except Exception as e:

        error_msg = (
            f"Function: {current_function_name} - "
            f"Failed to create user '{User_name}'. Reason: {e}"
        )

        logger.exception(error_msg)
        raise RuntimeError(error_msg) from e



@when("create_users_in_single_session_list")
def create_multiple_users(page, datatable):

    current_function_name = fh.get_function_name()
    User_name = None

    try:
        # Generate timestamp from your existing module
        timestamp = mf.timestamp()

        common_page = CommonPage(page)
        common_page.navigate_to_module("Users", None)

        user_page = UserPage(page)

        for row in datatable:

            User_name = row[0] + timestamp
            Pass_word = row[1] + timestamp
            First_Name = User_name
            Last_Name = User_name

            access_level = None
            create_user_scenario = "success"

            int_result = user_page.user_creation(
                User_name,
                Pass_word,
                access_level,
                First_Name,
                Last_Name,
                create_user_scenario
            )

            if int_result == 1:
                msg = f"User '{User_name}' created successfully"
                print(msg)
                logger.info(msg)

            else:
                raise AssertionError(
                    f"Failed to create user '{User_name}'"
                )

    except Exception as e:

        error_msg = (
            f"Function: {current_function_name} - "
            f"Failed to create user '{User_name}'. Reason: {e}"
        )

        logger.exception(error_msg)
        raise RuntimeError(error_msg) from e


@when("create_user_fixture_timestamp")
def create_user_with_mandatory_fields(page,timestamp):
    """
    ************************************************************
    Author: Nagaraju B
    Creation Date: Oct 2026
    Purpose: Used to create the user with mandatory fields
    ************************************************************
    """
    current_function_name = fh.get_function_name()
    Username = None

    try:
        common_page = CommonPage(page)
        common_page.navigate_to_module("Users", None)
        user_page = UserPage(page)
        test_data = fh.read_test_data("Users",current_function_name)
        Username = test_data["Username"]+timestamp
        Password = test_data["Password"]+timestamp
        access_level = None
        FirstName = test_data["FirstName"]+timestamp
        LastName = test_data["LastName"]+timestamp
        create_user_scenario = test_data["create_user_scenario"]
        int_result = user_page.user_creation(Username,Password,access_level,FirstName,LastName,create_user_scenario)
        if int_result==1:
            msg = f"User - '{Username}' - created successfully"
            print(msg)
            logger.info(msg)
        else:
            msg = f"Failed to create the user - '{Username}' "
            print(msg)
            raise AssertionError(msg)

        logger.info(f"Function: {current_function_name} - Successfully Created the user - {Username}")

    except Exception as e:
        error_msg = (
            f"Function: {current_function_name} - "
            f"Failed to create the user - '{Username}'. Reason: {e}"
        )
        logger.exception(error_msg)
        raise RuntimeError(error_msg) from e