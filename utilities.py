
import ast
import operator


# =====================================================
# 1. CALCULATOR UTILITY
# =====================================================

OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


def calculator(expression):
    """
    Safely evaluate mathematical expressions.

    Supported operations:
    Addition (+)
    Subtraction (-)
    Multiplication (*)
    Division (/)
    Modulus (%)
    Exponentiation (** or ^)
    """

    try:
        expression = expression.replace("^", "**")

        tree = ast.parse(expression, mode="eval")

        def evaluate(node):

            if isinstance(node, ast.Expression):
                return evaluate(node.body)

            elif isinstance(node, ast.Constant):
                if type(node.value) not in (int, float):
                    raise ValueError("Invalid number.")
                return node.value

            elif isinstance(node, ast.BinOp):

                operation = OPERATORS.get(type(node.op))

                if operation is None:
                    raise ValueError("Unsupported operator.")

                left = evaluate(node.left)
                right = evaluate(node.right)

                # Prevent excessively large exponent calculations
                if isinstance(node.op, ast.Pow) and abs(right) > 100:
                    raise ValueError("Exponent is too large.")

                return operation(left, right)

            elif isinstance(node, ast.UnaryOp):

                operation = OPERATORS.get(type(node.op))

                if operation is None:
                    raise ValueError("Unsupported unary operator.")

                return operation(evaluate(node.operand))

            else:
                raise ValueError("Invalid mathematical expression.")

        result = evaluate(tree)

        if isinstance(result, float) and result.is_integer():
            result = int(result)

        return f"Result: {result}"

    except ZeroDivisionError:
        return "Error: Cannot divide by zero."

    except (SyntaxError, ValueError, TypeError, OverflowError):
        return "Error: Invalid or unsupported calculation."


# =====================================================
# 2. MOCK WEATHER DATABASE
# =====================================================

# IMPORTANT:
# These are simulated weather values for demonstration.
# They are NOT connected to a live weather API.

WEATHER_DATA = {

    # India
    "hyderabad": {
        "temperature": 28,
        "condition": "Partly Cloudy"
    },

    "siddipet": {
        "temperature": 27,
        "condition": "Partly Cloudy"
    },

    "delhi": {
        "temperature": 24,
        "condition": "Sunny"
    },

    "mumbai": {
        "temperature": 30,
        "condition": "Humid"
    },

    "bangalore": {
        "temperature": 25,
        "condition": "Cloudy"
    },

    "chennai": {
        "temperature": 31,
        "condition": "Hot"
    },

    "kolkata": {
        "temperature": 27,
        "condition": "Rainy"
    },

    "pune": {
        "temperature": 26,
        "condition": "Clear"
    },

    "jaipur": {
        "temperature": 29,
        "condition": "Sunny"
    },

    "lucknow": {
        "temperature": 25,
        "condition": "Partly Cloudy"
    },

    "visakhapatnam": {
        "temperature": 29,
        "condition": "Humid"
    },

    # United States
    "chicago": {
        "temperature": 18,
        "condition": "Windy"
    },

    "new york": {
        "temperature": 16,
        "condition": "Cloudy"
    },

    "los angeles": {
        "temperature": 22,
        "condition": "Clear"
    },

    "san francisco": {
        "temperature": 19,
        "condition": "Foggy"
    },

    "houston": {
        "temperature": 30,
        "condition": "Humid"
    },

    # Europe
    "london": {
        "temperature": 14,
        "condition": "Rainy"
    },

    "paris": {
        "temperature": 17,
        "condition": "Cloudy"
    },

    "berlin": {
        "temperature": 15,
        "condition": "Partly Cloudy"
    },

    "rome": {
        "temperature": 23,
        "condition": "Sunny"
    },

    # Asia and Middle East
    "dubai": {
        "temperature": 35,
        "condition": "Sunny"
    },

    "singapore": {
        "temperature": 29,
        "condition": "Humid"
    },

    "tokyo": {
        "temperature": 20,
        "condition": "Partly Cloudy"
    },

    "seoul": {
        "temperature": 18,
        "condition": "Clear"
    },

    "bangkok": {
        "temperature": 32,
        "condition": "Hot"
    },

    "hong kong": {
        "temperature": 27,
        "condition": "Cloudy"
    },

    "sydney": {
        "temperature": 21,
        "condition": "Sunny"
    }

}


# =====================================================
# 3. WEATHER LOOKUP FUNCTION
# =====================================================

def weather_lookup(city):
    """
    Look up simulated weather information for a city.
    """

    if not city or not city.strip():
        return "Please provide a city name."

    city = city.strip().lower()

    weather = WEATHER_DATA.get(city)

    if weather is None:

        available_cities = ", ".join(
            name.title() for name in sorted(WEATHER_DATA)
        )

        return (
            f"Sorry, mock weather data is unavailable for "
            f"{city.title()}.\n\n"
            f"Available cities: {available_cities}."
        )

    temperature = weather["temperature"]
    condition = weather["condition"]

    return (
        f"Weather in {city.title()}: "
        f"{temperature}°C, {condition}.\n\n"
        "Note: This is simulated weather data, "
        "not a live weather forecast."
    )


# =====================================================
# 4. UTILITY STATUS FUNCTION
# =====================================================

def get_utility_status():
    """
    Return the status of available utility functions.
    """

    return (
        "All utilities are ready!\n"
        "- Calculator: Available\n"
        "- Mock Weather Lookup: Available\n"
        f"- Supported Cities: {len(WEATHER_DATA)}"
    )
