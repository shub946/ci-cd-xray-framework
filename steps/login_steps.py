from behave import given, when, then

@given("user is on login page")
def step_impl(context):
    print("Opening login page")

@when("user enters valid credentials")
def step_impl(context):
    print("Entering username & password")

@then("user should be logged in successfully")
def step_impl(context):
    assert True