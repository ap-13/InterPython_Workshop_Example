"""Tests for statistics functions within the Model layer."""

import pandas as pd
import pytest

@pytest.mark.parametrize(
    "test_df, test_colname, expected",
    [
        (pd.DataFrame(data=[[1, 5, 3], 
                            [7, 8, 9], 
                            [3, 4, 1]], 
                      columns=list("abc")),
        "a",
        7),
        (pd.DataFrame(data=[[0, 0, 0], 
                            [0, 0, 0], 
                            [0, 0, 0]], 
                      columns=list("abc")),
        "b",
        0),
        (pd.DataFrame(data=[[2, 6, 3], 
                            [1, 3, 6], 
                            [8, 9, 1]], 
                      columns=list("abc")),
        "c",
        6)
    ])
def test_max_mag(test_df, test_colname, expected):
    """Test max function works for array of zeroes and positive integers."""
    from lcanalyzer.models import max_mag
    assert max_mag(test_df, test_colname) == expected, "Max_mag is incorrect"

# def test_max_mag_integers():
#     # Test that max_mag function works for integers
#     from lcanalyzer.models import max_mag

#     test_input_df = pd.DataFrame(data=[[1, 5, 3], 
#                                        [7, 8, 9], 
#                                        [3, 4, 1]], columns=list("abc"))
#     test_input_colname = "a"
#     test_output = 7

#     assert max_mag(test_input_df, test_input_colname) == test_output, "Max_mag is incorrect"

# def test_max_mag_zeros():
#     # Test that max_mag function works for zeros
#     from lcanalyzer.models import max_mag

#     test_input_df = pd.DataFrame(data=[[0, 0, 0], 
#                                        [0, 0, 0], 
#                                        [0, 0, 0]], columns=list("abc"))
#     test_input_colname = "b"
#     test_output = 0

#     assert max_mag(test_input_df, test_input_colname) == test_output, "Max_mag is incorrect"
    
def test_mean_mag_integers():
    # Test that mean_mag function works for integers
    from lcanalyzer.models import mean_mag

    test_input_df = pd.DataFrame(data=[[1, 5, 3], 
                                       [7, 8, 9], 
                                       [3, 4, 1]], columns=list("abc"))
    test_input_colname = "c"
    test_output = 4.333333333333333
    
    assert mean_mag(test_input_df, test_input_colname) == test_output, "Mean_mag is incorrect"

def test_min_mag_negatives():
    # Test that min_mag function works for negative numbers
    from lcanalyzer.models import min_mag

    test_input_df = pd.DataFrame(data=[[-1, -5, -3], 
                                       [-7, -8, -9], 
                                       [-3, -4, -1]], columns=list("abc"))
    test_input_colname = "b"
    test_output = -8

    assert min_mag(test_input_df, test_input_colname) == test_output, "Min_mag is incorrect"