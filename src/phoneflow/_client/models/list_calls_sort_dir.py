from typing import Literal

ListCallsSortDir = Literal["asc", "desc"]

LIST_CALLS_SORT_DIR_VALUES: set[ListCallsSortDir] = {
    "asc",
    "desc",
}


def check_list_calls_sort_dir(value: str) -> ListCallsSortDir:
    if value in LIST_CALLS_SORT_DIR_VALUES:
        return value
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_CALLS_SORT_DIR_VALUES!r}"
    )
