Feature: User functionality

  Scenario: create user with mandatory fields
    Given user login to the application
    When create user with mandatory fields
    Then logout from application

  Scenario: verify duplicate user creation
    Given user login to the application
    When Verify duplicate user creation
    Then logout from application

  Scenario: verify error message without data
    Given user login to the application
    When verify error message without data
    Then logout from application

  Scenario Outline: Create Multiple Users

    Given user login to the application
    When create_multiple_user_'<Username>'
    Then logout from application

    Examples:
        | Username |
        | user1    |
        | user2    |
        | user3    |

  Scenario: Create multiple users in single session
    Given user login to the application
    When create_users_in_single_session_list
      | USS_1_    | PWD_1_    |
      | USS_2_    | PWD_2_    |
      | USS_3_    | PWD_3_    |
    Then logout from application

  Scenario: create user with mandatory fields using context variable
    Given user login to the application
    When create_user_fixture_timestamp
    Then logout from application

  Scenario: verify duplicate user creation
    Given user login to the application
    When create user with mandatory fields
    And verify error message without data
    And verify error message without data
    And Verify duplicate user creation
    Then logout from application
