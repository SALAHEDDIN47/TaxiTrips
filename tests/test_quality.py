import pandas as pd
import pytest

from taxitrips.quality import check_missing_values


def test_check_missing_values_returns_percentages():
    df = pd.DataFrame(
        {
            "trip_distance": [1.0, None, 3.0, None],
            "fare_amount": [10.0, 12.0, 14.0, 16.0],
        }
    )

    report = check_missing_values(df)

    assert report["trip_distance"] == 50.0
    assert report["fare_amount"] == 0.0


def test_check_missing_values_empty_dataframe_raises():
    with pytest.raises(ValueError):
        check_missing_values(pd.DataFrame())
