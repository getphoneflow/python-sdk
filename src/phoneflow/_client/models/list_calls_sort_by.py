from typing import Literal

ListCallsSortBy = Literal["durationMs", "startedAt", "totalCost"]

LIST_CALLS_SORT_BY_VALUES: set[ListCallsSortBy] = {
    "durationMs",
    "startedAt",
    "totalCost",
}


def check_list_calls_sort_by(value: str) -> ListCallsSortBy:
    if value in LIST_CALLS_SORT_BY_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_CALLS_SORT_BY_VALUES!r}"
    )
