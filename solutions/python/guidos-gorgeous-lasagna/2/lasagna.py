"""Calculate preparation and baking times for a lasagna."""
EXPECTED_BAKE_TIME = 40
PREPARATION_TIME = 2


def bake_time_remaining(elapsed_bake_time: int):
    """Return the remaining baking time in minutes."""
    return EXPECTED_BAKE_TIME - elapsed_bake_time


def preparation_time_in_minutes(number_of_layers: int):
    """Return the preparation time for the given number of layers."""
    return number_of_layers * PREPARATION_TIME


def elapsed_time_in_minutes(number_of_layers: int, elapsed_bake_time: int):
    """Return the total preparation and baking time already spent."""
    return preparation_time_in_minutes(number_of_layers) + elapsed_bake_time