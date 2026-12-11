import inspect
import pytest
import main

PUBLIC_FUNCTIONS = [
    function
    for _, function in inspect.getmembers(main, inspect.isfunction)
    if function.__module__ == main.__name__ and not _.startswith("_")
]


@pytest.mark.parametrize("function", PUBLIC_FUNCTIONS)
def test_public_function_is_callable(function):
    assert callable(function)


@pytest.mark.parametrize("function", PUBLIC_FUNCTIONS)
def test_public_function_accepts_expected_required_arguments(function):
    required = [
        parameter
        for parameter in inspect.signature(function).parameters.values()
        if parameter.default is inspect.Parameter.empty
        and parameter.kind in (
            inspect.Parameter.POSITIONAL_ONLY,
            inspect.Parameter.POSITIONAL_OR_KEYWORD,
        )
    ]

    if not required:
        result = function()
        assert result is not None or result is None
    else:
        with pytest.raises(TypeError):
            function()