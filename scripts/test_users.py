from pytest_bdd import scenarios

# Import common step definitions
from step_definitions.common_steps import *

# Import user step definitions
from step_definitions.user_steps import *

# Connect feature files
scenarios("../features")
